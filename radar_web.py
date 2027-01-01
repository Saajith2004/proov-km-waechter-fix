# radar_web.py
"""Serve the Breakdown Radar page and its data on this computer only.

Run:  python radar_web.py     then open  http://127.0.0.1:8000
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from radar import factor_report, load_history, ranked_fleet

HOST, PORT = "127.0.0.1", 8000
PAGE = Path(__file__).with_name("radar.html")


def radar_payload() -> dict:
    """Everything the page shows: headline numbers, factor table and the ranked cars."""
    history = load_history()
    fleet = ranked_fleet(history)
    flagged = fleet[fleet["rule_flag"]]
    budget = len(flagged)
    return {
        "summary": {
            "cars": len(fleet),
            "broke_down": int(fleet["broke_down"].sum()),
            "rule_flagged": budget,
            "rule_caught": int(flagged["broke_down"].sum()),
            "radar_caught": int(fleet.head(budget)["broke_down"].sum()),
        },
        "factors": factor_report(history).round(3).to_dict("records"),
        "cars": fleet.round(1).to_dict("records"),
    }


class Handler(BaseHTTPRequestHandler):
    def _send(self, body: bytes, content_type: str, status: int = 200) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path == "/api/radar":
            self._send(json.dumps(radar_payload()).encode(), "application/json")
        elif self.path in ("/", "/index.html") and PAGE.exists():
            self._send(PAGE.read_bytes(), "text/html; charset=utf-8")
        else:
            self._send(b"Not found", "text/plain", 404)


if __name__ == "__main__":
    print(f"Breakdown Radar on http://{HOST}:{PORT}  (Ctrl+C to stop)")
    HTTPServer((HOST, PORT), Handler).serve_forever()
