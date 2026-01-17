n = 0x4e0d91b948e22ffb2f57b479b58dfd3e3c93d0c12277ccb80dcbb399ad4361f91a0bb9f3951ac5f1c31980471992ad9e129476cf6305e05816576ea1029d6720050ce39e7f1bf616eca0081c4cce4f2e6a7ef269b777c9c19f6438f9d7b169c71af5fc7649d6d25a5cc0ef03617ba738fc0633bac5fdd14b5d2704b9f0a4d521
e = 65537
c = 0x604494f2831550b609367777f2216c57a3291ed27edb649f246c2e0c4f8785f1ca69dbb344d39f2dffa7bbfbd71b850bd17bffbbcc824075e6a15295ed3476327082c9f7a7344b50c5f04c8af387b9510ad597eb11679c6948e564a423bf0876eee33b0f398c44fa69489fb665fbdfef75e60dcf44864d33b6122dd3d588c32
approx_p = 0x84894dca81936a70df78ac1e86b1c6d7661322c53c0579cf67b7b0377497080d8670ae56e0b909a04669ea1e71b32fb275d5edefc18c

k = (n.bit_length() // 2) - approx_p.bit_length()
print(f"Trying {k} missing bits...")

p = None
for r in range(1 << k):
    candidate = approx_p + r
    if n % candidate == 0:
        p = candidate
        break

if not p:
    print("❌ Failed to find p")
    exit()

q = n // p
print("✅ Factors found")

phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)

m = pow(c, d, n)

hex_msg = hex(m)[2:]
if len(hex_msg) % 2:
    hex_msg = "0" + hex_msg

msg = bytes.fromhex(hex_msg)
print("FLAG:", msg.decode())
