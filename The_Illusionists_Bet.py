# Read the spin history file and extract winning symbols
key = []

with open("winning.txt") as f:
    for line in f:
        parts = line.strip().split('|')
        if len(parts) >= 4:
            outcome = parts[2].strip()
            symbol  = parts[3].strip()
            if outcome != "NO WIN":
                # Map symbols to single letters
                if symbol == "CHERRY": key.append("C")
                elif symbol == "LEMON": key.append("L")
                elif symbol == "PLUM":  key.append("P")
                elif symbol == "ORANGE": key.append("O")
                elif symbol == "BELL": key.append("B")
                elif symbol == "STAR": key.append("S")
                elif symbol == "SEVEN": key.append("7")

full_key = "".join(key)
print(full_key)  # this is your Vigenère key
