import base58

# 1. Base58 ciphertext
cipher_b58 = "OjhoIyW1OTvLZWkp2NWlOjhI0d6eCgWVQUhYDAPjiYZmQUGxaGS0V1oqm5m5SkFxAgSkiYW15eg4Skycm5xs0t"
cipher_bytes = base58.b58decode(cipher_b58)

# 2. Key from winning spins
key_letters = "CLPLLLLLLLCLLLLLLLLLCCLLLLCLLLLLLLLLLLLLLLLCCLCCLLLLLLCLLLLLLLLLLLCLLCLCCCLLCLLCLLLLLLLLLCLLCLLLLLLLLLLLLLCCLLLLLLLLCLLLC"  # full key, 121 letters
# Map symbols to ASCII byte values
key_bytes = [ord(k) for k in key_letters]

# 3. Decrypt (byte-wise Vigenère)
plaintext_bytes = []
for i, c in enumerate(cipher_bytes):
    k = key_bytes[i % len(key_bytes)]  # repeat key if shorter
    plaintext_bytes.append((c - k) % 256)

# 4. Convert to text
plaintext = ''.join(chr(b) for b in plaintext_bytes)
print(plaintext)
