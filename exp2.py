# Rail Fence Cipher

def rail_fence_encrypt(text, rails):
    fence = [[] for _ in range(rails)]
    rail = 0
    direction = 1

    for ch in text:
        fence[rail].append(ch)
        if rail == 0:
            direction = 1
        elif rail == rails - 1:
            direction = -1
        rail += direction

    return ''.join(''.join(row) for row in fence)

def rail_fence_decrypt(cipher, rails):
    n = len(cipher)
    pattern =[]
    rail = 0 
    direction = 1
    
    for i in range(n):
        pattern.append(rail)
        if rail == 0:
            direction = 1
        elif rail == rails - 1:
            direction = -1
        rail += direction
        
    indices = sorted(range(n), key=lambda x: pattern[x])
    result = [''] * n
    for i, index in enumerate(indices):
        result[index] = cipher[i]
    return ''.join(result)

# Main

text = "HELLO WORLD"
rails = 3

encrypted = rail_fence_encrypt(text, rails)
decrypted = rail_fence_decrypt(encrypted, rails)

print("====== Rail Fence Cipher ======")
print("Plaintext: ", text)
print("Rails: ", rails)
print("Encrypted: ", encrypted)
print("Decrypted: ", decrypted)
