import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from model.database import create_tables
from model.user_model import get_user, create_user
import controller.item_controller as item_controller
import controller.auth_controller as auth_controller   # <-- IMPORTE CERTO

class MyServer(BaseHTTPRequestHandler):
    
    def _set_headers(self, status=200, content_type="application/json"):
        self.send_response(status)
        self.send_header("Content-type", content_type)
        self.end_headers()

    def do_GET(self):
        if self.path == "/":
            self._set_headers(200, "text/html")
            with open("view/index.html", "rb") as f:
                self.wfile.write(f.read())

        elif self.path.endswith(".css"):
            self._set_headers(200, "text/css")
            with open("view" + self.path, "rb") as f:
                self.wfile.write(f.read())

        elif self.path.endswith(".js"):
            self._set_headers(200, "text/javascript")
            with open("view" + self.path, "rb") as f:
                self.wfile.write(f.read())

        elif self.path == "/items":
            self._set_headers()
            items = item_controller.listar()
            self.wfile.write(json.dumps(items).encode())

    def do_POST(self):
        length = int(self.headers["Content-Length"])
        body = self.rfile.read(length).decode()
        data = json.loads(body)

        # ---- LOGIN ----
        if self.path == "/login":
            username = data["username"]
            password = data["password"]

            # Agora usa a função login() do auth_controller
            login_ok = auth_controller.login(username, password)

            self._set_headers()
            self.wfile.write(json.dumps({"success": login_ok}).encode())
        
        # ---- CREATE ----
        elif self.path == "/create":
            item_controller.criar(data["name"], data["description"])
            self._set_headers()
            self.wfile.write(json.dumps({"success": True}).encode())

        # ---- UPDATE ----
        elif self.path == "/update":
            item_controller.editar(data["id"], data["name"], data["description"])
            self._set_headers()
            self.wfile.write(json.dumps({"success": True}).encode())

        # ---- DELETE ----
        elif self.path == "/delete":
            item_controller.deletar(data["id"])
            self._set_headers()
            self.wfile.write(json.dumps({"success": True}).encode())


# ---- BANCO E USUÁRIO ----
create_tables()

# Criar usuário padrão se não existir
try:
    create_user("Giovana", "1234")
except:
    pass

print("Server running on http://localhost:8000")
HTTPServer(("localhost", 8000), MyServer).serve_forever()


