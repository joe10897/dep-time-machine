"""Probe: cryptography behaviour across eras (offline, deterministic)."""
import base64

from cryptography.exceptions import InvalidTag
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes, hmac
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


def show(label, fn):
    try:
        print(label, repr(fn()))
    except Exception as exc:
        print(label, type(exc).__name__, str(exc))


KEY = base64.urlsafe_b64encode(bytes(range(32)))
# 1. Fernet round trip + token structure (IV/timestamp are random: shape only)
f = Fernet(KEY)
token = f.encrypt(b"hello drift")
show("fernet roundtrip:", lambda: f.decrypt(token))
show("fernet token len:", lambda: len(token))
# 2. Fernet invalid token error path
show("fernet bad token:", lambda: f.decrypt(b"not-a-token"))
show("fernet bad key:", lambda: Fernet(b"short"))
# 3. SHA-256 / HMAC known answers
d = hashes.Hash(hashes.SHA256()); d.update(b"abc")
show("sha256:", lambda: d.finalize().hex())
h = hmac.HMAC(b"key", hashes.SHA256()); h.update(b"msg")
show("hmac:", lambda: h.finalize().hex())
# 4. AES-GCM deterministic ciphertext + tamper error
aes = AESGCM(bytes(range(32)))
ct = aes.encrypt(bytes(range(12)), b"secret data", b"aad")
show("aesgcm ct:", lambda: ct.hex())
def tamper():
    bad = bytearray(ct); bad[0] ^= 1
    return aes.decrypt(bytes(range(12)), bytes(bad), b"aad")
show("aesgcm tamper:", tamper)
# 5. PBKDF2 known answer
kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=b"salt", iterations=1000)
show("pbkdf2:", lambda: kdf.derive(b"password").hex())
# 6. legacy algorithm availability (removals are drift)
from cryptography.hazmat.primitives.ciphers import algorithms
show("has TripleDES:", lambda: hasattr(algorithms, "TripleDES"))
show("has ARC4:", lambda: hasattr(algorithms, "ARC4"))
show("has Blowfish:", lambda: hasattr(algorithms, "Blowfish"))
# 7. invalid PEM load error path
from cryptography.hazmat.primitives.serialization import load_pem_private_key
show("bad pem:", lambda: load_pem_private_key(b"-----BEGIN PRIVATE KEY-----\nAAAA\n-----END PRIVATE KEY-----\n", password=None))
