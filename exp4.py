from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
import time, os

data = b"Performance Test Message"

# AES

aes_key = os.urandom(16)
aes_iv = os.urandom(16)
aes_cipher = Cipher(algorithms.AES(aes_key), modes.CBC(aes_iv))
start = time.perf_counter()
for _ in range(100000):
    encryptor = aes_cipher.encryptor()
    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(data) + padder.finalize()
    enc = encryptor.update(padded_data) + encryptor.finalize()
aes_time = time.perf_counter() - start

#DES

des_key = os.urandom(16)
des_iv = os.urandom(8)
des_cipher = Cipher(algorithms.TripleDES(des_key), modes.CBC(des_iv))
start = time.perf_counter()
for _ in range(100000):
    encryptor = des_cipher.encryptor()
    padder = padding.PKCS7(64).padder()
    padded_data = padder.update(data) + padder.finalize()
    enc = encryptor.update(padded_data) + encryptor.finalize()
des_time = time.perf_counter() - start

print(f"AES Time for 10,000 encryptions: {aes_time:.4f}s")
print(f"DES Time for 10,000 encryptions: {des_time:.4f}s")
print(f"AES is {'faster' if aes_time < des_time else 'slower'} than DES by {abs(aes_time - des_time):.4f}s")
