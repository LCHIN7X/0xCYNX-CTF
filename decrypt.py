import binascii

# --- 1. The Recovered Prime Factor (p) ---
p = 6941491539037483960955260108105523106381075595915945898332941632962277133004665022619054016693170945055236936707493079200038837088541325836675203025923771

# --- 2. Original Challenge Data ---
n = 0x4e0d91b948e22ffb2f57b479b58dfd3e3c93d0c12277ccb80dcbb399ad4361f91a0bb9f3951ac5f1c31980471992ad9e129476cf6305e05816576ea1029d6720050ce39e7f1bf616eca0081c4cce4f2e6a7ef269b777c9c19f6438f9d7b169c71af5fc7649d6d25a5cc0ef03617ba738fc0633bac5fdd14b5d2704b9f0a4d521
e = 65537
c = 0x604494f2831550b609367777f2216c57a3291ed27edb649f246c2e0c4f8785f1ca69dbb344d39f2dffa7bbfbd71b850bd17bffbbcc824075e6a15295ed3476327082c9f7a7344b50c5f04c8af387b9510ad597eb11679c6948e564a423bf0876eee33b0f398c44fa69489fb665fbdfef75e60dcf44864d33b6122dd3d588c32

# --- 3. Decryption Logic ---
# Calculate the other prime factor q
q = n // p

# Calculate Euler's totient phi
phi = (p - 1) * (q - 1)

# Calculate private key d
# pow(e, -1, phi) is the modular inverse of e mod phi
d = pow(e, -1, phi)

# Decrypt ciphertext
m = pow(c, d, n)

# --- 4. Decode to Text ---
try:
    # Convert integer m to hex, remove '0x', then unhexlify to bytes
    flag_hex = hex(m)[2:]
    
    # Ensure even length for unhexlify
    if len(flag_hex) % 2 != 0:
        flag_hex = '0' + flag_hex
        
    flag = binascii.unhexlify(flag_hex).decode()
    print(f"\n[+] Decrypted Flag: {flag}")

except Exception as err:
    print(f"[-] Error decoding: {err}")