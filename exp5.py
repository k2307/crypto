import random
def gcd(a, b):
    while b: a, b = b, a % b
    return a

def modinv(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x

def generate_keys():
    p, q = 61, 53
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 17
    d = modinv(e, phi)
    return (e, n), (d, n)

def encrypt(msg, pub_key):
    e, n = pub_key
    return [pow(ord(c), e, n) for c in msg]

def decrypt(cipher, priv_key):
    d, n = priv_key
    return ''.join([chr(pow(c, d, n)) for c in cipher])

pub, priv = generate_keys()
message = "HELLO"
cipher = encrypt(message, pub)
decoded = decrypt(cipher, priv)
print("Public Key:", pub)
print("Private Key:", priv)
print("Original Message:", message)
print("Encrypted Message:", cipher)
print("Decrypted Message:", decoded)
