from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import time

state = {"cmd": "stop", "mode": 0, "intensity": 0, "updated_at": 0}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/state':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(state).encode())
    
    def do_POST(self):
        if self.path == '/set':
            length = int(self.headers['Content-Length'])
            data = json.loads(self.rfile.read(length))
            state.update(data)
            state['updated_at'] = time.time()
            self.send_response(200)
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
    
    def log_message(self, format, *args):
        pass

HTTPServer(('0.0.0.0', 8080), Handler).serve_forever()
