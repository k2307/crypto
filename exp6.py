import random
def generate_keys():
    p = 467 
    g = 2
    x = random.randint(2, p-2)
    y = pow(g, x, p)
    return (p, g, y), x

def encrypt(msg, p , g, y):
    k = random.randint(2, p-2)
    a = pow(g, k, p)
    encrypted = [(ord(c), a, (pow(y, k, p) * ord(c)) % p) for c in msg]
    return encrypted

def decrypt(cipher, p, x):
    result = ''
    for _, a, b in cipher:
        s = pow(a, x, p)
        s_inv = pow(s, p - 2, p)
        result += chr((b * s_inv) % p)
    return result

p, g, x, y = generate_keys()
message = "HI"
cipher = encrypt(message, p, g, y)
decoded = decrypt(cipher, p, x)

print("Private Key x:", x, " | Public Key y:", y)
print("Original Message:", message)
print("Encrypted Cipher:", cipher)
print("Decrypted Message:", decoded)
