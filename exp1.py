# Caesar Cipher

def caesar_encrypt(text, key):
    result = ""
    for ch in text:
        if ch.isupper():
            result += chr((ord(ch) - ord('A') + key) % 26 + ord('A'))
        elif ch.islower():
            result += chr((ord(ch) - ord('a') + key) % 26 + ord('a'))
        else:
            result += ch
    return result

def caesar_decrypt(text, key):
    return caesar_encrypt(text, -key)


def mono_encrypt(text, plain_alpha, cipher_alpha):
    result = ""
    for ch in text:
        if ch.upper() in plain_alpha:
            index = plain_alpha.index(ch.upper())
            new_char = cipher_alpha[index]
            
            # Preserve case
            if ch.islower():
                result += new_char.lower()
            else:
                result += new_char
        else:
            result += ch
    return result


def mono_decrypt(text, plain_alpha, cipher_alpha):
    return mono_encrypt(text, cipher_alpha, plain_alpha)

# Main
# ===== Caesar Cipher =====
plaintext = "Hello, World!"
key = 5

encrypted = caesar_encrypt(plaintext, key)
decrypted = caesar_decrypt(encrypted, key)

print("===== Caesar Cipher =====")
print("Plaintext:", plaintext)
print("Key:", key)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)


# ===== Monoalphabetic Cipher =====
plain_alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
cipher_alpha = "QWERTYUIOPASDFGHJKLZXCVBNM"

plaintext2 = "Hello"

encrypted2 = mono_encrypt(plaintext2, plain_alpha, cipher_alpha)
decrypted2 = mono_decrypt(encrypted2, plain_alpha, cipher_alpha)

print("\n===== Monoalphabetic Cipher =====")
print("Plaintext:", plaintext2)
print("Encrypted:", encrypted2)
print("Decrypted:", decrypted2)