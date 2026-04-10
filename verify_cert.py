import json
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization

def verify():
    with open("outputs/certificates/cert.json", "r") as f:
        cert = json.load(f)

    data = cert["data"]
    signature = bytes.fromhex(cert["signature"])

    with open("public_key.pem", "rb") as f:
        public_key = serialization.load_pem_public_key(f.read())

    encoded = json.dumps(data, sort_keys=True).encode()

    try:
        public_key.verify(
            signature,
            encoded,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        print("✅ Certificate VALID (trusted & untampered)")
    except:
        print("❌ Certificate INVALID (tampered or fake)")

if __name__ == "__main__":
    verify()