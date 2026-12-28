# dep-time-machine report

Snippet: `research/probes/cryptography_probe.py`  ·  Eras: `research/probes/eras_cryptography.json`

# dep-time-machine results

## Summary

Era                        | Exit | Stdout   | Stderr  | Warnings | Time  | Installed           
-------------------------- | ---- | -------- | ------- | -------- | ----- | --------------------
2021 (cryptography 36.0.1) | 0    | 13 lines | 0 lines | 0        | 0.22s | cryptography==36.0.1
2024 (cryptography 44.0.0) | 0    | 13 lines | 6 lines | 3        | 0.1s  | cryptography==44.0.0
2026 (cryptography 51.0.1) | 0    | 13 lines | 4 lines | 2        | 0.08s | cryptography==51.0.1

## Warnings

- 2021 (cryptography 36.0.1): no warnings
- 2024 (cryptography 44.0.0): 3 warning(s) (CryptographyDeprecationWarning x3)
  - CryptographyDeprecationWarning: TripleDES has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.TripleDES and will be removed from cryptography.hazmat.primit...
  - CryptographyDeprecationWarning: ARC4 has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.ARC4 and will be removed from cryptography.hazmat.primitives.ciphe...
  - CryptographyDeprecationWarning: Blowfish has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.Blowfish and will be removed from cryptography.hazmat.primitiv...
- 2026 (cryptography 51.0.1): 2 warning(s) (CryptographyDeprecationWarning x2)
  - CryptographyDeprecationWarning: TripleDES has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.TripleDES and will be removed from cryptography.hazmat.primit...
  - CryptographyDeprecationWarning: ARC4 has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.ARC4 and will be removed from cryptography.hazmat.primitives.ciphe...
- New in 2024 (cryptography 44.0.0): CryptographyDeprecationWarning: ARC4 has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.ARC4 and will be removed from cryptography.hazmat.primitives.ciphers.
- New in 2024 (cryptography 44.0.0): CryptographyDeprecationWarning: Blowfish has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.Blowfish and will be removed from cryptography.hazmat.primitives.
- New in 2024 (cryptography 44.0.0): CryptographyDeprecationWarning: TripleDES has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.TripleDES and will be removed from cryptography.hazmat.primitive
- Gone in 2026 (cryptography 51.0.1): CryptographyDeprecationWarning: Blowfish has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.Blowfish and will be removed from cryptography.hazmat.primitives.

## 2021 (cryptography 36.0.1)

Exit code: 0  |  0.22s  |  cryptography==36.0.1

### stdout
```
fernet roundtrip: b'hello drift'
fernet token len: 100
fernet bad token: InvalidToken 
fernet bad key: Error Invalid base64-encoded string: number of data characters (5) cannot be 1 more than a multiple of 4
sha256: 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
hmac: '2d93cbc1be167bcb1637a4a23cbff01a7878f0c50ee833954ea5221bb1b8c628'
aesgcm ct: '3467b569a091e27fec35f62cff4b60399c364e2d5c878c1f87b693'
aesgcm tamper: InvalidTag 
pbkdf2: '632c2812e46d4604102ba7618e9d6d7d2f8128f6266b4a03264d2a0460b7dcb3'
has TripleDES: True
has ARC4: True
has Blowfish: True
bad pem: ValueError ('Could not deserialize key data. The data may be in an incorrect format, it may be encrypted with an unsupported algorithm, or it may be an unsupported key type (e.g. EC curves with explicit parameters).', [_OpenSSLErrorWithText(code=218529960, lib=13, reason=168, reason_text=b'error:0D0680A8:asn1 encoding routines:asn1_check_tlen:wrong tag'), _OpenSSLErrorWithText(code=218595386, lib=13, reason=58, reason_text=b'error:0D07803A:asn1 encoding routines:asn1_item_embed_d2i:nested asn1 error'), _OpenSSLErrorWithText(code=151498765, lib=9, reason=13, reason_text=b'error:0907B00D:PEM routines:PEM_read_bio_PrivateKey:ASN1 lib')])
```

## 2024 (cryptography 44.0.0)

Exit code: 0  |  0.1s  |  cryptography==44.0.0

### stdout
```
fernet roundtrip: b'hello drift'
fernet token len: 100
fernet bad token: InvalidToken 
fernet bad key: ValueError Fernet key must be 32 url-safe base64-encoded bytes.
sha256: 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
hmac: '2d93cbc1be167bcb1637a4a23cbff01a7878f0c50ee833954ea5221bb1b8c628'
aesgcm ct: '3467b569a091e27fec35f62cff4b60399c364e2d5c878c1f87b693'
aesgcm tamper: InvalidTag 
pbkdf2: '632c2812e46d4604102ba7618e9d6d7d2f8128f6266b4a03264d2a0460b7dcb3'
has TripleDES: True
has ARC4: True
has Blowfish: True
bad pem: ValueError ('Could not deserialize key data. The data may be in an incorrect format, the provided password may be incorrect, it may be encrypted with an unsupported algorithm, or it may be an unsupported key type (e.g. EC curves with explicit parameters).', [<OpenSSLError(code=503841036, lib=60, reason=524556, reason_text=unsupported)>, <OpenSSLError(code=109052072, lib=13, reason=168, reason_text=wrong tag)>, <OpenSSLError(code=109576458, lib=13, reason=524554, reason_text=nested asn1 error)>])
```

### stderr
```
/home/hatch/workspace/proactivity/dep-time-machine/research/probes/cryptography_probe.py:45: CryptographyDeprecationWarning: TripleDES has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.TripleDES and will be removed from cryptography.hazmat.primitives.ciphers.algorithms in 48.0.0.
  show("has TripleDES:", lambda: hasattr(algorithms, "TripleDES"))
/home/hatch/workspace/proactivity/dep-time-machine/research/probes/cryptography_probe.py:46: CryptographyDeprecationWarning: ARC4 has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.ARC4 and will be removed from cryptography.hazmat.primitives.ciphers.algorithms in 48.0.0.
  show("has ARC4:", lambda: hasattr(algorithms, "ARC4"))
/home/hatch/workspace/proactivity/dep-time-machine/research/probes/cryptography_probe.py:47: CryptographyDeprecationWarning: Blowfish has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.Blowfish and will be removed from cryptography.hazmat.primitives.ciphers.algorithms in 45.0.0.
  show("has Blowfish:", lambda: hasattr(algorithms, "Blowfish"))
```

## 2026 (cryptography 51.0.1)

Exit code: 0  |  0.08s  |  cryptography==51.0.1

### stdout
```
fernet roundtrip: b'hello drift'
fernet token len: 100
fernet bad token: InvalidToken 
fernet bad key: ValueError Fernet key must be 32 url-safe base64-encoded bytes.
sha256: 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
hmac: '2d93cbc1be167bcb1637a4a23cbff01a7878f0c50ee833954ea5221bb1b8c628'
aesgcm ct: '3467b569a091e27fec35f62cff4b60399c364e2d5c878c1f87b693'
aesgcm tamper: InvalidTag 
pbkdf2: '632c2812e46d4604102ba7618e9d6d7d2f8128f6266b4a03264d2a0460b7dcb3'
has TripleDES: True
has ARC4: True
has Blowfish: True
bad pem: ValueError Could not deserialize key data. The data may be in an incorrect format, it may be encrypted with an unsupported algorithm, or it may be an unsupported key type (e.g. EC curves with explicit parameters). Details: ASN.1 parsing error: unexpected tag (got Tag { value: 0, constructed: false, class: Universal })
```

### stderr
```
/home/hatch/workspace/proactivity/dep-time-machine/research/probes/cryptography_probe.py:45: CryptographyDeprecationWarning: TripleDES has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.TripleDES and will be removed from cryptography.hazmat.primitives.ciphers.algorithms in 48.0.0.
  show("has TripleDES:", lambda: hasattr(algorithms, "TripleDES"))
/home/hatch/workspace/proactivity/dep-time-machine/research/probes/cryptography_probe.py:46: CryptographyDeprecationWarning: ARC4 has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.ARC4 and will be removed from cryptography.hazmat.primitives.ciphers.algorithms in 48.0.0.
  show("has ARC4:", lambda: hasattr(algorithms, "ARC4"))
```

## Diffs (consecutive eras)

--- stdout: 2021 (cryptography 36.0.1) → 2024 (cryptography 44.0.0) ---
--- 2021 (cryptography 36.0.1) stdout
+++ 2024 (cryptography 44.0.0) stdout
@@ -1,7 +1,7 @@
 fernet roundtrip: b'hello drift'
 fernet token len: 100
 fernet bad token: InvalidToken 
-fernet bad key: Error Invalid base64-encoded string: number of data characters (5) cannot be 1 more than a multiple of 4
+fernet bad key: ValueError Fernet key must be 32 url-safe base64-encoded bytes.
 sha256: 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
 hmac: '2d93cbc1be167bcb1637a4a23cbff01a7878f0c50ee833954ea5221bb1b8c628'
 aesgcm ct: '3467b569a091e27fec35f62cff4b60399c364e2d5c878c1f87b693'
@@ -10,4 +10,4 @@
 has TripleDES: True
 has ARC4: True
 has Blowfish: True
-bad pem: ValueError ('Could not deserialize key data. The data may be in an incorrect format, it may be encrypted with an unsupported algorithm, or it may be an unsupported key type (e.g. EC curves with explicit parameters).', [_OpenSSLErrorWithText(code=218529960, lib=13, reason=168, reason_text=b'error:0D0680A8:asn1 encoding routines:asn1_check_tlen:wrong tag'), _OpenSSLErrorWithText(code=218595386, lib=13, reason=58, reason_text=b'error:0D07803A:asn1 encoding routines:asn1_item_embed_d2i:nested asn1 error'), _OpenSSLErrorWithText(code=151498765, lib=9, reason=13, reason_text=b'error:0907B00D:PEM routines:PEM_read_bio_PrivateKey:ASN1 lib')])
+bad pem: ValueError ('Could not deserialize key data. The data may be in an incorrect format, the provided password may be incorrect, it may be encrypted with an unsupported algorithm, or it may be an unsupported key type (e.g. EC curves with explicit parameters).', [<OpenSSLError(code=503841036, lib=60, reason=524556, reason_text=unsupported)>, <OpenSSLError(code=109052072, lib=13, reason=168, reason_text=wrong tag)>, <OpenSSLError(code=109576458, lib=13, reason=524554, reason_text=nested asn1 error)>])

--- stderr: 2021 (cryptography 36.0.1) → 2024 (cryptography 44.0.0) ---
--- 2021 (cryptography 36.0.1) stderr
+++ 2024 (cryptography 44.0.0) stderr
@@ -0,0 +1,6 @@
+<path>:45: CryptographyDeprecationWarning: TripleDES has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.TripleDES and will be removed from cryptography.hazmat.primitives.ciphers.algorithms in 48.0.0.
+  show("has TripleDES:", lambda: hasattr(algorithms, "TripleDES"))
+<path>:46: CryptographyDeprecationWarning: ARC4 has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.ARC4 and will be removed from cryptography.hazmat.primitives.ciphers.algorithms in 48.0.0.
+  show("has ARC4:", lambda: hasattr(algorithms, "ARC4"))
+<path>:47: CryptographyDeprecationWarning: Blowfish has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.Blowfish and will be removed from cryptography.hazmat.primitives.ciphers.algorithms in 45.0.0.
+  show("has Blowfish:", lambda: hasattr(algorithms, "Blowfish"))

--- stdout: 2024 (cryptography 44.0.0) → 2026 (cryptography 51.0.1) ---
--- 2024 (cryptography 44.0.0) stdout
+++ 2026 (cryptography 51.0.1) stdout
@@ -10,4 +10,4 @@
 has TripleDES: True
 has ARC4: True
 has Blowfish: True
-bad pem: ValueError ('Could not deserialize key data. The data may be in an incorrect format, the provided password may be incorrect, it may be encrypted with an unsupported algorithm, or it may be an unsupported key type (e.g. EC curves with explicit parameters).', [<OpenSSLError(code=503841036, lib=60, reason=524556, reason_text=unsupported)>, <OpenSSLError(code=109052072, lib=13, reason=168, reason_text=wrong tag)>, <OpenSSLError(code=109576458, lib=13, reason=524554, reason_text=nested asn1 error)>])
+bad pem: ValueError Could not deserialize key data. The data may be in an incorrect format, it may be encrypted with an unsupported algorithm, or it may be an unsupported key type (e.g. EC curves with explicit parameters). Details: ASN.1 parsing error: unexpected tag (got Tag { value: 0, constructed: false, class: Universal })

--- stderr: 2024 (cryptography 44.0.0) → 2026 (cryptography 51.0.1) ---
--- 2024 (cryptography 44.0.0) stderr
+++ 2026 (cryptography 51.0.1) stderr
@@ -2,5 +2,3 @@
   show("has TripleDES:", lambda: hasattr(algorithms, "TripleDES"))
 <path>:46: CryptographyDeprecationWarning: ARC4 has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.ARC4 and will be removed from cryptography.hazmat.primitives.ciphers.algorithms in 48.0.0.
   show("has ARC4:", lambda: hasattr(algorithms, "ARC4"))
-<path>:47: CryptographyDeprecationWarning: Blowfish has been moved to cryptography.hazmat.decrepit.ciphers.algorithms.Blowfish and will be removed from cryptography.hazmat.primitives.ciphers.algorithms in 45.0.0.
-  show("has Blowfish:", lambda: hasattr(algorithms, "Blowfish"))
