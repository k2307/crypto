import hashlib

def compute_sha1(text):
    sha1 = hashlib.sha1()
    sha1.update(text.encode('utf-8'))
    return sha1.hexdigest()

texts = [
    "Hello, World!",
    "Information Security Lab",
    "SHA-1 Hashing",
    "Python Programming",
]

print("=" * 55)
print(f"{'Message':<30} {'SHA-1 Digest'}")
print("=" * 55)
for t in texts:
    digest = compute_sha1(t)
    print(f"{t:<30} {digest}")
    
print("=" * 55)
print("\nNote: Identical messages always produce identical digests.")
print("Even a small 1-char change produces a completely different hash.")

msg1 = "password"
msg2 = "password"
print(f"\n'{msg1}' -> {compute_sha1(msg1)}")
print(f"'{msg2}' -> {compute_sha1(msg2)}")
