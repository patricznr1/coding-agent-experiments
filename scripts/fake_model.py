"""A small local server that plays the model, so that Claude Code runs without an account.

It answers the first request with one Bash call and records what Claude Code sends back.
"""

import json
from http.server import BaseHTTPRequestHandler


class FakeModel(BaseHTTPRequestHandler):
    command = ""
    results = []

    def log_message(self, *_):
        pass

    def do_HEAD(self):
        self.send_response(200)
        self.end_headers()

    do_GET = do_HEAD

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("content-length", 0))) or b"{}")
        if "count_tokens" in self.path:
            return self.reply_json({"input_tokens": 1})
        seen = [
            block
            for message in body.get("messages", [])
            if isinstance(message.get("content"), list)
            for block in message["content"]
            if block.get("type") == "tool_result"
        ]
        FakeModel.results.extend(json.dumps(block.get("content")) for block in seen)
        has_bash = any(tool.get("name") == "Bash" for tool in body.get("tools", []))
        call = has_bash and not seen
        if call:
            block = {"type": "tool_use", "id": "toolu_1", "name": "Bash", "input": {}}
            delta = {
                "type": "input_json_delta",
                "partial_json": json.dumps({"command": FakeModel.command, "description": "test"}),
            }
        else:
            block, delta = {"type": "text", "text": ""}, {"type": "text_delta", "text": "done"}
        message = {
            "id": "msg_1", "type": "message", "role": "assistant", "model": body.get("model", "x"),
            "content": [], "stop_reason": None, "stop_sequence": None,
            "usage": {"input_tokens": 1, "output_tokens": 1},
        }  # fmt: skip
        if not body.get("stream"):
            content = {"type": "text", "text": "done"}
            return self.reply_json({**message, "content": [content], "stop_reason": "end_turn"})
        stop = "tool_use" if call else "end_turn"
        events = [
            {"type": "message_start", "message": message},
            {"type": "content_block_start", "index": 0, "content_block": block},
            {"type": "content_block_delta", "index": 0, "delta": delta},
            {"type": "content_block_stop", "index": 0},
            {
                "type": "message_delta",
                "delta": {"stop_reason": stop, "stop_sequence": None},
                "usage": {"output_tokens": 1},
            },
            {"type": "message_stop"},
        ]
        self.send_response(200)
        self.send_header("content-type", "text/event-stream")
        self.end_headers()
        for item in events:
            self.wfile.write(f"event: {item['type']}\ndata: {json.dumps(item)}\n\n".encode())

    def reply_json(self, data):
        payload = json.dumps(data).encode()
        self.send_response(200)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)
