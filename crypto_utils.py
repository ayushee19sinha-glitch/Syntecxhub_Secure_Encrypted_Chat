import os
import json
import base64
import time
import hashlib
import hmac
from cryptography.hazmat.primitives import padding, hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from config import MASTER_PASSWORD, SALT, ITERATIONS


def derive_keys():
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=64,  # 32 for AES + 32 for HMAC
        salt=SALT,
        iterations=ITERATIONS,
        backend=default_backend()
    )
    key_material = kdf.derive(MASTER_PASSWORD)
    return key_material[:32], key_material[32:]


def encrypt_message(message: str):
    aes_key, hmac_key = derive_keys()
    iv = os.urandom(16)

    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(message.encode()) + padder.finalize()

    cipher = Cipher(algorithms.AES(aes_key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(padded_data) + encryptor.finalize()

    timestamp = str(time.time()).encode()

    data = iv + ciphertext + timestamp
    mac = hmac.new(hmac_key, data, hashlib.sha256).digest()

    packet = {
        "iv": base64.b64encode(iv).decode(),
        "ciphertext": base64.b64encode(ciphertext).decode(),
        "timestamp": timestamp.decode(),
        "hmac": base64.b64encode(mac).decode()
    }

    return json.dumps(packet)


def decrypt_message(packet_json: str):
    aes_key, hmac_key = derive_keys()
    packet = json.loads(packet_json)

    iv = base64.b64decode(packet["iv"])
    ciphertext = base64.b64decode(packet["ciphertext"])
    timestamp = packet["timestamp"].encode()
    received_mac = base64.b64decode(packet["hmac"])

    data = iv + ciphertext + timestamp
    calculated_mac = hmac.new(hmac_key, data, hashlib.sha256).digest()

    if not hmac.compare_digest(received_mac, calculated_mac):
        raise Exception("Integrity check failed!")

    if abs(time.time() - float(timestamp.decode())) > 30:
        raise Exception("Replay attack detected!")

    cipher = Cipher(algorithms.AES(aes_key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    padded_data = decryptor.update(ciphertext) + decryptor.finalize()

    unpadder = padding.PKCS7(128).unpadder()
    data = unpadder.update(padded_data) + unpadder.finalize()

    return data.decode()