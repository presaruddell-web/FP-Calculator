from http.server import HTTPServer, BaseHTTPRequestHandler
import json
from pathlib import Path
import numpy as n

from Validate import BN, FP, HEX, SEM, StdBN, StdHEX

DIR = Path(__file__).parent / "templates"

PORT = 8300  #Just choose a port

TYPES = {
    "Float": FP,
    "Int": FP,
    "Bin": BN,
    "stdBin": StdBN,
    "Hex": HEX,
    "stdHex": StdHEX,
    "Sem": SEM

}

class CalcHand(BaseHTTPRequestHandler):

    #grabs our files and prepare us to loads them
    def do_GET(self):

        #How to read
        route = {
            "/": ("index.html", "text/html; charset=utf-8"),
            "/index.html": ("index.html", "text/html; charset=utf-8"),
            "/styles.css": ("styles.css", "text/css; charset=utf-8"),
            "/script.js": ("script.js", "application/javascript; charset=utf-8"),
        }
        if self.path not in route:
            self.send_error(404, "File not found")
            return

        #after check it saves the path and type of the files in template
        filename, content_type = route[self.path]
        file_path = DIR / filename

        with open(file_path, "rb") as f:
            cc = f.read()

        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.end_headers()
        self.wfile.write(cc)

    #what happens when we press the button
    def do_POST(self):
        #abort if not from calculate function request
        if self.path != "/calculate":
            self.send_error(404, "Missing Endpoint")
            return

        #The payload from script
        cc_len = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(cc_len).decode("utf-8"))

        try:
            type1 = body.get("type1", "")
            val1 = body.get("val1", "")
            type2 = body.get("type2", "None")
            val2 = body.get("val2", "")
            op = body.get("op", "")

            num1 = TYPES[type1](val1)

            if type2 == "None":
                res_v = num1
            else:
                num2 = TYPES[type2](val2)

                match op:
                    case "add":
                        res_v = num1 + num2
                    case "subtract":
                        res_v = num1 - num2
                    case "multiply":
                        res_v = num1 * num2
                    case "divide":
                        res_v = num1 / num2
                    case _:
                        raise ValueError("Unexpected Errorr")
            self._send_json(
                200,
                {
                    "ok": True,
                    "sem": res_v.disSEM,
                    "fp": res_v.disFP,
                    "hex": res_v.disHex,
                }
            )
            
        except Exception as ex:
          msg = str(ex) if str(ex) and str(ex) != "HALP" else "Invalid input format"
          self._send_json(400, {"ok": False, "error": msg})

    
    def _send_json(self, status: int, payload: dict):
      rw = json.dumps(payload).encode("utf-8")
      self.send_response(status)
      self.send_header("Content-Type", "application/json")
      self.send_header("Content-Length", str(len(rw)))
      self.end_headers()
      self.wfile.write(rw)




if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", PORT), CalcHand)
    print(f"HAIIII the Calculator Device is Online localhost at http://127.0.0.1:{PORT}")
    server.serve_forever()
