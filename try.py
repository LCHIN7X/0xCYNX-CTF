import base64
import string

def extract_readable_sequences(data, min_len=8):
    readable = set(string.printable)
    current = ""
    results = []

    for b in data:
        c = chr(b)
        if c in readable:
            current += c
        else:
            if len(current) >= min_len:
                results.append(current)
            current = ""

    if len(current) >= min_len:
        results.append(current)

    return results


def solve():
    footer = "OjhoIyW1OTvLZWkp2NWlOjhI0d6eCgWVQUhYDAPjiYZmQUGxaGS0V1oqm5m5SkFxAgSkiYW15eg4Skycm5xs0t"

    # Fix Base64 padding
    while len(footer) % 4 != 0:
        footer += "="

    # Decode Base64
    decoded_bytes = base64.b64decode(footer)

    print("[+] Base64 decoded length:", len(decoded_bytes))

    # Extract readable traces
    traces = extract_readable_sequences(decoded_bytes)

    print("\n[+] Readable character traces found:\n")
    for t in traces:
        print(t)

    # Show the longest readable trace
    if traces:
        longest = max(traces, key=len)
        print("\n[!] LONGEST READABLE TRACE:")
        print(longest)


if __name__ == "__main__":
    solve()
