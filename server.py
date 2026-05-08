import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from resource import list_tasks, get_task, create_task, update_task, delete_task


class TaskHandler(BaseHTTPRequestHandler):

    def _send_response(self, status_code, data):
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def _read_body(self):
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length)
        return json.loads(body) if body else {}


    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        query_str = parsed.query
        params = parse_qs(query_str)

        if path == "/tasks":
            priority = params.get("priority", [None])[0]
            status = params.get("status", [None])[0]
            tasks = list_tasks(priority,status)
            self._send_response(200, {"tasks": tasks})

        elif path.startswith("/tasks/"):
            try:
                task_id = int(path.split("/")[-1])
                task = get_task(task_id)
                if task:
                    self._send_response(200, {"task": task})
                else:
                    self._send_response(404, {"error": "Task not found"})
            except ValueError:
                self._send_response(400, {"error": "Invalid task ID"})

        else:
            self._send_response(404, {"error": "Not found"})

    # create a new task
    def do_POST(self):
        if self.path == "/tasks":
            try:
                body = self._read_body()
                title = body.get("title", "")
                description = body.get("description", "")
                priority = body.get("priority", "")
                due_date = body.get("due_date", "")
                status = body.get("status", "")
                create_task(title, description, priority, due_date, status)
                self._send_response(201, {"message": "Task created"})
                
            except Exception as e:
                self._send_response(400, {"error": str(e)})
        else:
            self._send_response(404, {"error": "Not found"})

    # update a task
    def do_PUT(self):
        if self.path.startswith("/tasks/"):
            try:
                task_id = int(self.path.split("/")[-1])
                body = self._read_body()
                title = body.get("title")
                description = body.get("description")
                priority = body.get("priority")
                due_date = body.get("due_date")
                status = body.get("status")
                update_task(task_id, title, description, priority, due_date, status)
                self._send_response(200, {"message": "Task updated"})
            except ValueError:
                self._send_response(400, {"error": "Invalid task ID"})
            except Exception as e:
                self._send_response(400, {"error": str(e)})
        else:
            self._send_response(404, {"error": "Not found"})

    # DELETE /tasks/<id>  -> delete a task
    def do_DELETE(self):
        if self.path.startswith("/tasks/"):
            try:
                task_id = int(self.path.split("/")[-1])
                delete_task(task_id)
                self._send_response(200, {"message": "Task deleted"})
            except ValueError:
                self._send_response(400, {"error": "Invalid task ID"})
            except Exception as e:
                self._send_response(400, {"error": str(e)})
        else:
            self._send_response(404, {"error": "Not found"})


def run_server(port=8000):
    server = HTTPServer(("localhost", port), TaskHandler)
    print(f"Server running on http://localhost:{port}")
    print("Routes:")
    print("  GET    /tasks        - List all tasks")
    print("  GET    /tasks/<id>   - Get a task")
    print("  POST   /tasks        - Create a task")
    print("  PUT    /tasks/<id>   - Update a task")
    print("  DELETE /tasks/<id>   - Delete a task")
    server.serve_forever()


if __name__ == "__main__":
    run_server()
