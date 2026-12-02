
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

students = [
    {"name": "Asha", "score": 86},
    {"name": "Bala", "score": 72},
    {"name": "Charan", "score": 91},
    {"name": "Divya", "score": 78},
    {"name": "Ezhil", "score": 95}
]


class ScoreAPI(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/api/scores":

            response = json.dumps(students).encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(response)))
            self.end_headers()

            self.wfile.write(response)

        else:
            self.send_response(404)
            self.end_headers()


server = HTTPServer(("localhost", 8000), ScoreAPI)

print("Student Scores API running at http://localhost:8000/api/scores")

server.serve_forever()
