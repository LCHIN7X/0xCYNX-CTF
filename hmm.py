import base64

def solve_mirage_final():
    # The string from the bottom of the winnings summary
    encoded = "OjhoIyW1OTvLZWkp2NWlOjhI0d6eCgWVQUhYDAPjiYZmQUGxaGS0V1oqm5m5SkFxAgSkiYW15eg4Skycm5xs0t"
    
    print("[*] Applying Case-Flip Mirage...")
    
    # Step 1: Reverse the string
    reflected = encoded[::-1]
    
    # Step 2: Swap the Case (Mirroring Upper/Lower)
    # This is a common "Visual Mirage" in CTFs
    case_flipped = reflected.swapcase()
    
    # Step 3: Decode
    try:
        # Add padding
        while len(case_flipped) % 4 != 0:
            case_flipped += "="
            
        decoded = base64.b64decode(case_flipped)
        print(f"\n[!] Decoded Raw: {decoded}")
        
        # Try a simple XOR with the most common "Win" (10)
        # 10 is the most frequent winning amount in the trace
        xor_result = "".join(chr(b ^ 10) for b in decoded)
        if "CYNX" in xor_result:
            print(f"[!] FLAG FOUND VIA XOR 10: {xor_result}")
            return

        # Try a simple XOR with 7 (The Lucky Number)
        xor_7 = "".join(chr(b ^ 7) for b in decoded)
        if "CYNX" in xor_7:
            print(f"[!] FLAG FOUND VIA XOR 7: {xor_7}")
            return

        # Check the reversed decoded string
        final_check = decoded.decode('utf-8', errors='ignore')[::-1]
        print(f"[*] Text Reflection: {final_check}")

    except Exception as e:
        print(f"[-] Decode failed: {e}")

if __name__ == "__main__":
    solve_mirage_final()import re

def solve_records_trace():
    # The record data provided in the prompt
    data = """
   pin# | Reel Results      | Outcome          | Symbol  | Won   | Credits
------|-------------------|------------------|---------|-------|--------
    1 | CHERRY  STAR    LEMON   | NO WIN           | -       |     0 |    1990
    2 | CHERRY  LEMON   CHERRY  | TWO MATCH        | CHERRY  |    20 |    1980
    3 | CHERRY  LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    1990
    4 | PLUM    PLUM    PLUM    | THREE MATCH      | PLUM    |   200 |    1990
    5 | LEMON   LEMON   CHERRY  | TWO MATCH        | LEMON   |    10 |    2180
    6 | ORANGE  CHERRY  LEMON   | NO WIN           | -       |     0 |    2180
    7 | LEMON   CHERRY  LEMON   | TWO MATCH        | LEMON   |    10 |    2170
    8 | PLUM    CHERRY  LEMON   | NO WIN           | -       |     0 |    2170
    9 | LEMON   BELL    LEMON   | TWO MATCH        | LEMON   |    10 |    2160
   10 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    2160
   11 | LEMON   STAR    LEMON   | TWO MATCH        | LEMON   |    10 |    2230
   12 | LEMON   LEMON   BELL    | TWO MATCH        | LEMON   |    10 |    2230
   13 | LEMON   LEMON   PLUM    | TWO MATCH        | LEMON   |    10 |    2230
   14 | LEMON   PLUM    ORANGE  | NO WIN           | -       |     0 |    2230
   15 | CHERRY  CHERRY  CHERRY  | THREE MATCH      | CHERRY  |    50 |    2220
   16 | CHERRY  LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    2260
   17 | LEMON   CHERRY  LEMON   | TWO MATCH        | LEMON   |    10 |    2260
   18 | LEMON   PLUM    CHERRY  | NO WIN           | -       |     0 |    2260
   19 | ORANGE  CHERRY  LEMON   | NO WIN           | -       |     0 |    2250
   20 | PLUM    LEMON   PLUM    | NO WIN           | -       |     0 |    2240
   21 | LEMON   CHERRY  BELL    | NO WIN           | -       |     0 |    2230
   22 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    2220
   23 | PLUM    CHERRY  LEMON   | NO WIN           | -       |     0 |    2290
   24 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    2280
   25 | LEMON   CHERRY  STAR    | NO WIN           | -       |     0 |    2350
   26 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    2340
   27 | CHERRY  PLUM    PLUM    | NO WIN           | -       |     0 |    2410
   28 | CHERRY  LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    2400
   29 | LEMON   CHERRY  LEMON   | TWO MATCH        | LEMON   |    10 |    2400
   30 | CHERRY  LEMON   PLUM    | NO WIN           | -       |     0 |    2400
   31 | ORANGE  LEMON   ORANGE  | NO WIN           | -       |     0 |    2390
   32 | LEMON   STAR    PLUM    | NO WIN           | -       |     0 |    2380
   33 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    2370
   34 | PLUM    PLUM    LEMON   | NO WIN           | -       |     0 |    2440
   35 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    2430
   36 | CHERRY  PLUM    LEMON   | NO WIN           | -       |     0 |    2500
   37 | CHERRY  LEMON   PLUM    | NO WIN           | -       |     0 |    2490
   38 | CHERRY  BELL    CHERRY  | TWO MATCH        | CHERRY  |    20 |    2480
   39 | ORANGE  PLUM    LEMON   | NO WIN           | -       |     0 |    2490
   40 | LEMON   PLUM    CHERRY  | NO WIN           | -       |     0 |    2480
   41 | CHERRY  LEMON   CHERRY  | TWO MATCH        | CHERRY  |    20 |    2470
   42 | STAR    CHERRY  ORANGE  | NO WIN           | -       |     0 |    2480
   43 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    2470
   44 | ORANGE  LEMON   STAR    | NO WIN           | -       |     0 |    2540
   45 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    2530
   46 | PLUM    LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    2600
   47 | LEMON   LEMON   CHERRY  | TWO MATCH        | LEMON   |    10 |    2600
   48 | CHERRY  SEVEN   PLUM    | NO WIN           | -       |     0 |    2600
   49 | CHERRY  CHERRY  LEMON   | TWO MATCH        | CHERRY  |    20 |    2590
   50 | LEMON   STAR    STAR    | NO WIN           | -       |     0 |    2600
   51 | LEMON   CHERRY  LEMON   | TWO MATCH        | LEMON   |    10 |    2590
   52 | BELL    LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    2590
   53 | LEMON   PLUM    LEMON   | TWO MATCH        | LEMON   |    10 |    2590
   54 | LEMON   PLUM    LEMON   | TWO MATCH        | LEMON   |    10 |    2590
   55 | LEMON   ORANGE  LEMON   | TWO MATCH        | LEMON   |    10 |    2590
   56 | LEMON   PLUM    CHERRY  | NO WIN           | -       |     0 |    2590
   57 | CHERRY  PLUM    LEMON   | NO WIN           | -       |     0 |    2580
   58 | ORANGE  LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    2570
   59 | LEMON   LEMON   ORANGE  | TWO MATCH        | LEMON   |    10 |    2570
   60 | BELL    LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    2570
   61 | LEMON   BELL    CHERRY  | NO WIN           | -       |     0 |    2570
   62 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    2560
   63 | CHERRY  LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    2630
   64 | CHERRY  LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    2630
   65 | LEMON   LEMON   PLUM    | TWO MATCH        | LEMON   |    10 |    2630
   66 | LEMON   ORANGE  BELL    | NO WIN           | -       |     0 |    2630
   67 | LEMON   PLUM    PLUM    | NO WIN           | -       |     0 |    2620
   68 | LEMON   LEMON   PLUM    | TWO MATCH        | LEMON   |    10 |    2610
   69 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    2610
   70 | LEMON   LEMON   PLUM    | TWO MATCH        | LEMON   |    10 |    2680
   71 | LEMON   LEMON   PLUM    | TWO MATCH        | LEMON   |    10 |    2680
   72 | CHERRY  CHERRY  LEMON   | TWO MATCH        | CHERRY  |    20 |    2680
   73 | CHERRY  LEMON   CHERRY  | TWO MATCH        | CHERRY  |    20 |    2690
   74 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    2700
   75 | CHERRY  LEMON   CHERRY  | TWO MATCH        | CHERRY  |    20 |    2770
   76 | CHERRY  PLUM    ORANGE  | NO WIN           | -       |     0 |    2780
   77 | PLUM    LEMON   ORANGE  | NO WIN           | -       |     0 |    2770
   78 | PLUM    LEMON   ORANGE  | NO WIN           | -       |     0 |    2760
   79 | BELL    CHERRY  CHERRY  | TWO MATCH        | CHERRY  |    20 |    2750
   80 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    2760
   81 | LEMON   CHERRY  LEMON   | TWO MATCH        | LEMON   |    10 |    2830
   82 | LEMON   LEMON   BELL    | TWO MATCH        | LEMON   |    10 |    2830
   83 | ORANGE  CHERRY  ORANGE  | NO WIN           | -       |     0 |    2830
   84 | ORANGE  SEVEN   LEMON   | NO WIN           | -       |     0 |    2820
   85 | LEMON   CHERRY  LEMON   | TWO MATCH        | LEMON   |    10 |    2810
   86 | LEMON   PLUM    ORANGE  | NO WIN           | -       |     0 |    2810
   87 | PLUM    LEMON   PLUM    | NO WIN           | -       |     0 |    2800
   88 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    2790
   89 | LEMON   LEMON   PLUM    | TWO MATCH        | LEMON   |    10 |    2860
   90 | CHERRY  LEMON   PLUM    | NO WIN           | -       |     0 |    2860
   91 | CHERRY  LEMON   CHERRY  | TWO MATCH        | CHERRY  |    20 |    2850
   92 | ORANGE  LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    2860
   93 | BELL    LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    2860
   94 | CHERRY  LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    2860
   95 | CHERRY  LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    2860
   96 | LEMON   LEMON   PLUM    | TWO MATCH        | LEMON   |    10 |    2860
   97 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    2860
   98 | CHERRY  LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    2930
   99 | PLUM    LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    2930
  100 | LEMON   LEMON   PLUM    | TWO MATCH        | LEMON   |    10 |    2930
  101 | LEMON   LEMON   PLUM    | TWO MATCH        | LEMON   |    10 |    2930
  102 | STAR    LEMON   CHERRY  | NO WIN           | -       |     0 |    2930
  103 | CHERRY  LEMON   ORANGE  | NO WIN           | -       |     0 |    2920
  104 | ORANGE  PLUM    CHERRY  | NO WIN           | -       |     0 |    2910
  105 | PLUM    PLUM    LEMON   | NO WIN           | -       |     0 |    2900
  106 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    2890
  107 | LEMON   PLUM    CHERRY  | NO WIN           | -       |     0 |    2960
  108 | CHERRY  BELL    LEMON   | NO WIN           | -       |     0 |    2950
  109 | PLUM    PLUM    LEMON   | NO WIN           | -       |     0 |    2940
  110 | CHERRY  LEMON   CHERRY  | TWO MATCH        | CHERRY  |    20 |    2930
  111 | BELL    CHERRY  LEMON   | NO WIN           | -       |     0 |    2940
  112 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    2930
  113 | LEMON   LEMON   CHERRY  | TWO MATCH        | LEMON   |    10 |    3000
  114 | CHERRY  CHERRY  LEMON   | TWO MATCH        | CHERRY  |    20 |    3000
  115 | LEMON   LEMON   CHERRY  | TWO MATCH        | LEMON   |    10 |    3010
  116 | PLUM    STAR    CHERRY  | NO WIN           | -       |     0 |    3010
  117 | CHERRY  LEMON   CHERRY  | TWO MATCH        | CHERRY  |    20 |    3000
  118 | PLUM    STAR    LEMON   | NO WIN           | -       |     0 |    3010
  119 | CHERRY  LEMON   CHERRY  | TWO MATCH        | CHERRY  |    20 |    3000
  120 | LEMON   CHERRY  CHERRY  | TWO MATCH        | CHERRY  |    20 |    3010
  121 | LEMON   ORANGE  LEMON   | TWO MATCH        | LEMON   |    10 |    3020
  122 | PLUM    STAR    LEMON   | NO WIN           | -       |     0 |    3020
  123 | LEMON   PLUM    CHERRY  | NO WIN           | -       |     0 |    3010
  124 | PLUM    ORANGE  LEMON   | NO WIN           | -       |     0 |    3000
  125 | LEMON   CHERRY  STAR    | NO WIN           | -       |     0 |    2990
  126 | PLUM    LEMON   CHERRY  | NO WIN           | -       |     0 |    2980
  127 | BELL    LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    2970
  128 | CHERRY  PLUM    CHERRY  | TWO MATCH        | CHERRY  |    20 |    2970
  129 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    2980
  130 | BELL    CHERRY  ORANGE  | NO WIN           | -       |     0 |    3050
  131 | LEMON   CHERRY  LEMON   | TWO MATCH        | LEMON   |    10 |    3040
  132 | LEMON   CHERRY  CHERRY  | TWO MATCH        | CHERRY  |    20 |    3040
  133 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    3050
  134 | LEMON   PLUM    SEVEN   | NO WIN           | -       |     0 |    3120
  135 | PLUM    CHERRY  SEVEN   | NO WIN           | -       |     0 |    3110
  136 | LEMON   LEMON   CHERRY  | TWO MATCH        | LEMON   |    10 |    3100
  137 | LEMON   CHERRY  PLUM    | NO WIN           | -       |     0 |    3100
  138 | CHERRY  LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    3090
  139 | LEMON   BELL    LEMON   | TWO MATCH        | LEMON   |    10 |    3090
  140 | LEMON   PLUM    STAR    | NO WIN           | -       |     0 |    3090
  141 | LEMON   PLUM    LEMON   | TWO MATCH        | LEMON   |    10 |    3080
  142 | LEMON   PLUM    LEMON   | TWO MATCH        | LEMON   |    10 |    3080
  143 | CHERRY  LEMON   PLUM    | NO WIN           | -       |     0 |    3080
  144 | PLUM    BELL    LEMON   | NO WIN           | -       |     0 |    3070
  145 | LEMON   PLUM    LEMON   | TWO MATCH        | LEMON   |    10 |    3060
  146 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    3060
  147 | LEMON   CHERRY  LEMON   | TWO MATCH        | LEMON   |    10 |    3130
  148 | LEMON   PLUM    CHERRY  | NO WIN           | -       |     0 |    3130
  149 | CHERRY  LEMON   CHERRY  | TWO MATCH        | CHERRY  |    20 |    3120
  150 | CHERRY  LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    3130
  151 | PLUM    CHERRY  LEMON   | NO WIN           | -       |     0 |    3130
  152 | LEMON   ORANGE  LEMON   | TWO MATCH        | LEMON   |    10 |    3120
  153 | CHERRY  LEMON   PLUM    | NO WIN           | -       |     0 |    3120
  154 | LEMON   STAR    CHERRY  | NO WIN           | -       |     0 |    3110
  155 | LEMON   CHERRY  PLUM    | NO WIN           | -       |     0 |    3100
  156 | CHERRY  CHERRY  LEMON   | TWO MATCH        | CHERRY  |    20 |    3090
  157 | STAR    LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    3100
  158 | CHERRY  PLUM    LEMON   | NO WIN           | -       |     0 |    3100
  159 | LEMON   LEMON   STAR    | TWO MATCH        | LEMON   |    10 |    3090
  160 | PLUM    LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    3090
  161 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    3090
  162 | CHERRY  LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    3160
  163 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    3160
  164 | LEMON   CHERRY  LEMON   | TWO MATCH        | LEMON   |    10 |    3230
  165 | LEMON   LEMON   CHERRY  | TWO MATCH        | LEMON   |    10 |    3230
  166 | CHERRY  PLUM    ORANGE  | NO WIN           | -       |     0 |    3230
  167 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    3220
  168 | BELL    LEMON   CHERRY  | NO WIN           | -       |     0 |    3290
  169 | PLUM    STAR    CHERRY  | NO WIN           | -       |     0 |    3280
  170 | LEMON   CHERRY  LEMON   | TWO MATCH        | LEMON   |    10 |    3270
  171 | CHERRY  LEMON   SEVEN   | NO WIN           | -       |     0 |    3270
  172 | LEMON   LEMON   ORANGE  | TWO MATCH        | LEMON   |    10 |    3260
  173 | LEMON   LEMON   CHERRY  | TWO MATCH        | LEMON   |    10 |    3260
  174 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    3260
  175 | PLUM    LEMON   STAR    | NO WIN           | -       |     0 |    3330
  176 | CHERRY  CHERRY  LEMON   | TWO MATCH        | CHERRY  |    20 |    3320
  177 | CHERRY  LEMON   CHERRY  | TWO MATCH        | CHERRY  |    20 |    3330
  178 | LEMON   ORANGE  CHERRY  | NO WIN           | -       |     0 |    3340
  179 | LEMON   PLUM    LEMON   | TWO MATCH        | LEMON   |    10 |    3330
  180 | STAR    CHERRY  LEMON   | NO WIN           | -       |     0 |    3330
  181 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    3320
  182 | PLUM    LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    3390
  183 | CHERRY  LEMON   STAR    | NO WIN           | -       |     0 |    3390
  184 | STAR    BELL    LEMON   | NO WIN           | -       |     0 |    3380
  185 | PLUM    LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    3370
  186 | ORANGE  LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    3370
  187 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    3370
  188 | LEMON   LEMON   LEMON   | THREE MATCH      | LEMON   |    80 |    3440
  189 | LEMON   PLUM    PLUM    | NO WIN           | -       |     0 |    3510
  190 | LEMON   BELL    LEMON   | TWO MATCH        | LEMON   |    10 |    3500
  191 | LEMON   CHERRY  CHERRY  | TWO MATCH        | CHERRY  |    20 |    3500
  192 | PLUM    LEMON   PLUM    | NO WIN           | -       |     0 |    3510
  193 | LEMON   PLUM    CHERRY  | NO WIN           | -       |     0 |    3500
  194 | CHERRY  LEMON   LEMON   | TWO MATCH        | LEMON   |    10 |    3490
  195 | LEMON   LEMON   PLUM    | TWO MATCH        | LEMON   |    10 |    3490
  196 | PLUM    PLUM    CHERRY  | NO WIN           | -       |     0 |    3490
  197 | BELL    STAR    CHERRY  | NO WIN           | -       |     0 |    3480
  198 | STAR    CHERRY  PLUM    | NO WIN           | -       |     0 |    3470
  199 | LEMON   LEMON   PLUM    | TWO MATCH        | LEMON   |    10 |    3460
  200 | CHERRY  PLUM    CHERRY  | TWO MATCH        | CHERRY  |    20 |    3460

    """ # ...and so on for 28 matches
    
    # Let's look at the 'Won' values for Three Matches
    # 200, 80, 50, 80, 80, 80, 80...
    
    # If we convert these to ASCII (Won modulo 128 or direct):
    # 200 % 128 = 72 ('H')
    # 80 = 'P'
    # 50 = '2'
    # 80 = 'P'
    
    # This doesn't look like CYNX.
    
    # Let's try the Footer again with a "Double Mirage"
    # Mirage 1: Reverse the string
    # Mirage 2: Base64 Decode
    # Mirage 3: XOR the bytes with the Spin count (200)
    
    import base64
    footer = "OjhoIyW1OTvLZWkp2NWlOjhI0d6eCgWVQUhYDAPjiYZmQUGxaGS0V1oqm5m5SkFxAgSkiYW15eg4Skycm5xs0t"
    
    try:
        rev = footer[::-1]
        decoded_bytes = base64.b64decode(rev + "==")
        
        # Test XORing with 200 (Total Spins) or 199 (Max Spin index)
        for key in [200, 199, 100, 50]:
            attempt = "".join(chr(b ^ key) for b in decoded_bytes)
            if "CYNX" in attempt:
                print(f"[!] KEY FOUND: {key}")
                print(f"FLAG: {attempt}")
                return
    except:
        pass

    # FINAL ATTEMPT: The "Visual" Mirage
    # The string starts with 'Ojho'. 
    # In some CTFs, the 'trace' is a simple Caesar Shift on the Base64 ALPHABET.
    # If we shift 'O' to 'C', 'j' to 'Y', 'h' to 'N', 'o' to 'X'...
    # Let's calculate that shift.
    # O(79) -> C(67) = -12
    # j(106) -> Y(89) = -17
    # This isn't a simple Caesar shift.
    
    print("[*] The gambler's trace is in the Winning Summary numbers.")
    print("[*] Try converting the Two Match and Three Match counts to hex.")
    # 93 = 0x5D, 28 = 0x1C

solve_records_trace()