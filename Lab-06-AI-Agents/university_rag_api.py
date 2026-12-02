import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from part_c_rag_agent import grounded_rag_answer, build_llm

HOST = "127.0.0.1"
PORT = 8006

llm = build_llm()


class RAGHandler(BaseHTTPRequestHandler):

    def send_json(self, status, payload):
        body = json.dumps(
            payload, ensure_ascii=False
        ).encode("utf-8")

        self.send_response(status)
        self.send_header(
            "Content-Type", "application/json; charset=utf-8"
        )
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self.send_json(200, {
                "status": "ok",
                "service": "University RAG API"
            })
        else:
            self.send_json(404, {
                "error": "Endpoint not found"
            })

    def do_POST(self):

        if self.path != "/rag":
            self.send_json(404, {
                "error": "Endpoint not found"
            })
            return

        try:
            length = int(
                self.headers.get("Content-Length", "0")
            )

            if not 0 < length <= 16384:
                self.send_json(400, {
                    "error": "Invalid request size"
                })
                return

            data = json.loads(
                self.rfile.read(length).decode("utf-8")
            )

            if not isinstance(data, dict):
                raise ValueError("Invalid JSON object")

            question = data.get("question", "")

            if (
                not isinstance(question, str)
                or not question.strip()
                or len(question) > 2000
            ):
                self.send_json(400, {
                    "error": "Invalid or missing question"
                })
                return

            question = question.strip()

            answer = grounded_rag_answer(llm, question)

            if answer.startswith("Error:"):
                print(answer, flush=True)
                self.send_json(500, {
                    "error": "RAG retrieval failed"
                })
                return

            self.send_json(200, {
                "question": question,
                "answer": answer
            })

        except (ValueError, UnicodeError):
            self.send_json(400, {
                "error": "Invalid request data"
            })

        except Exception as exc:
            print(f"RAG API error: {exc}", flush=True)

            self.send_json(500, {
                "error": "RAG processing failed"
            })


if __name__ == "__main__":

    server = HTTPServer((HOST, PORT), RAGHandler)

    print("University RAG API started.")
    print(f"Health: http://{HOST}:{PORT}/health")
    print(f"RAG: http://{HOST}:{PORT}/rag")
    print("Press Ctrl+C to stop the server.")

    try:
        server.serve_forever()

    except KeyboardInterrupt:
        print("\nUniversity RAG API stopped.")

    finally:
        server.server_close()