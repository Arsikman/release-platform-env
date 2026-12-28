from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from openfeature import api
from openfeature.contrib.provider.flagd import FlagdProvider
from openfeature.evaluation_context import EvaluationContext

# адрес flagd берётся из переменных FLAGD_HOST и FLAGD_PORT
api.set_provider(FlagdProvider())
flags = api.get_client()


class Cart(BaseHTTPRequestHandler):
    def do_GET(self):
        user = self.path.strip("/") or "guest"
        who = EvaluationContext(targeting_key=user)
        new = flags.get_boolean_value("new-cart", False, who)
        text = "НОВАЯ корзина" if new else "старая корзина"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(f"{user}: {text}\n".encode())

    def log_message(self, *args):
        pass


ThreadingHTTPServer(("", 8080), Cart).serve_forever()
