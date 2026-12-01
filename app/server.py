from http.server import HTTPServer, BaseHTTPRequestHandler
import json
from pathlib import Path
import numpy as n

from Validate import BN, FP, HEX, SEM, StdBN, StdHEX

DIR = Path(__file__).parent

PORT: int #Just choose a port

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
        pass

    #what happens when we press the button
    def do_POST(self):
        pass

if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", PORT), CalcHand)
    print(f"HAIIII the Calculator Device is Online localhost at http://127.0.0.1:{PORT}")
    server.serve_forever()
