# Python 3, stdlib only. Unpaid call returns 402 with x402 payment requirements.
import json, urllib.request, urllib.error
body = json.dumps({"tipo": "transaccion", "contenido": "0x<64-hex-hash>"}).encode()
req = urllib.request.Request("https://meridian-verify.musicapositiva1.workers.dev/verify",
    data=body, headers={"Content-Type": "application/json"})
try:
    print(urllib.request.urlopen(req).read().decode())
except urllib.error.HTTPError as e:
    print(e.code, e.read().decode())
