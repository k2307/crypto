import hashlib 

def coompute_md5(message):
    return hashlib.md5(message.encode()).hexdigest()

def verify_integrity(original, received):
    hash1 = coompute_md5(original)
    hash2 = coompute_md5(received)
    print(f"Sender hash: {hash1}")
    print(f"Receiver hash: {hash2}")
    if hash1 == hash2:
        print("Integrity verified: The message is intact.")
    else:
        print("Integrity compromised: The message has been altered.")
        
original_message = "This is a secret message."
received_message = "This is a secret message."

print("=== MD5 Message Integrity Check ===")
verify_integrity(original_message, received_message)

print("\n=== After Tampering ===")
tampered_message = "This is a secret message with modifications."
verify_integrity(original_message, tampered_message)