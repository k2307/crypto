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

def sign(message, private_key):
    d, n = private_key
    msg_hash = sum(ord(c) for c in message) % n
    signature = pow(msg_hash, d, n)
    return signature

def verify(message, signature, public_key):
    e, n = public_key
    msg_hash = sum(ord(c) for c in message) % n
    decrypted_hash = pow(signature, e, n)
    return msg_hash == decrypted_hash

pub, priv = generate_keys()
message = "Hello RSA"
signature = sign(message, priv)
print("Message:", message)
print("Signature:", signature)
print("Valid?: ", verify("Hello XYZ", signature, pub))

print("\nTampered Message Verification:")
print("Valid?: ", verify("Hello XYZ", signature, pub))