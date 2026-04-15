import strings
from collections import Counter

def encrypt(text, key):
    table = str.maketrans(string.ascii_lowercase, key)
    return text.lower().translate(table)

def break_cipher(cipher_text):
    english_freq = 'etaoinshrdlcumwfgypbvkjxqz'
    count = Counter(c for c in cipher_text if c.isalpha())
    cipher_freq = ''.join(c for c, _ in count.most_common())
    
    mapping = {}
    for i, ch in enumerate(cipher_freq):
        if i < len(english_freq):
            mapping[ch] = english_freq[i]
    
    decrypted = ''
    for ch in cipher_text:
        if ch.isalpha():
            decrypted += mapping.get(ch, ch)
        else:
            decrypted += ch
    return decrypted

key = 'qwertyuiopasdfghjklzxcvbnm'
plain = 'hello this a secret message'
cipher = encrypt(plain, key)
broken = break_cipher(cipher)

print("Original: ", plain)
print("Encrypted: ", cipher)
print("Decrypted: ", broken) 
