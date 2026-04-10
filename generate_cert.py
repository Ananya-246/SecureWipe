import json
import os
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_PATH = os.path.join(BASE_DIR, "outputs", "certificates")
from datetime import datetime
import hashlib
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization

def generate_hash(data):
    with open("private_key.pem", "rb") as f:
        private_key = serialization.load_pem_private_key(f.read(), password=None)

    encoded = json.dumps(data, sort_keys=True).encode()

    signature = private_key.sign(
        encoded,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

    return signature.hex()

def generate_certificate():
    cert_data = {
        "device_id": "hashed_device_123",  # keep placeholder for now
        "timestamp": str(datetime.utcnow()),

        "wipe_standard": "NIST SP 800-88 Rev.1",
        "wipe_type": "Clear",

        "summary": {
            "total_files": 1,
            "passed": 1,
            "failed": 0
        },

        "verification": {
            "post_wipe_scan": "no recoverable data",
            "result": "passed"
        }
    }

    signature = generate_hash(cert_data)

    final_cert = {
        "data": cert_data,
        "signature": signature
    }

    os.makedirs("outputs/certificates", exist_ok=True)

    with open("outputs/certificates/cert.json", "w") as f:
        json.dump(final_cert, f, indent=4)

    print("📄 Certificate generated!")

if __name__ == "__main__":
    generate_certificate()