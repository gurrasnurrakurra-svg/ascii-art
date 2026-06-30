import sys
import random
import os

if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# ANSI-färgkoder
RESET  = "\033[0m"
BOLD   = "\033[1m"

FÄRGER = {
    "Eldröd":    "\033[91m",
    "Havsblå":   "\033[96m",
    "Lönngrön":  "\033[92m",
    "Gyllene":   "\033[93m",
    "Lila":      "\033[95m",
    "Vit":       "\033[97m",
}

REGNBÅGE = ["\033[91m", "\033[93m", "\033[92m", "\033[96m", "\033[94m", "\033[95m"]

# ASCII-teckenbibliotek (7 rader höga block-bokstäver)
TECKEN = {
    "A": ["  █████  ", " ██   ██ ", "██     ██", "█████████", "██     ██", "██     ██", "██     ██"],
    "B": ["████████ ", "██     ██", "██     ██", "████████ ", "██     ██", "██     ██", "████████ "],
    "C": [" ███████ ", "██     ██", "██       ", "██       ", "██       ", "██     ██", " ███████ "],
    "D": ["████████ ", "██     ██", "██     ██", "██     ██", "██     ██", "██     ██", "████████ "],
    "E": ["█████████", "██       ", "██       ", "███████  ", "██       ", "██       ", "█████████"],
    "F": ["█████████", "██       ", "██       ", "███████  ", "██       ", "██       ", "██       "],
    "G": [" ███████ ", "██     ██", "██       ", "██  ████ ", "██     ██", "██     ██", " ████████"],
    "H": ["██     ██", "██     ██", "██     ██", "█████████", "██     ██", "██     ██", "██     ██"],
    "I": ["████████", "   ██   ", "   ██   ", "   ██   ", "   ██   ", "   ██   ", "████████"],
    "J": ["████████", "      ██", "      ██", "      ██", "██    ██", "██    ██", " ██████ "],
    "K": ["██     ██", "██    ██ ", "██   ██  ", "█████    ", "██   ██  ", "██    ██ ", "██     ██"],
    "L": ["██       ", "██       ", "██       ", "██       ", "██       ", "██       ", "█████████"],
    "M": ["███   ███", "████ ████", "██ ███ ██", "██  █  ██", "██     ██", "██     ██", "██     ██"],
    "N": ["██     ██", "███    ██", "████   ██", "██ ██  ██", "██  ██ ██", "██   ████", "██    ███"],
    "O": [" ███████ ", "██     ██", "██     ██", "██     ██", "██     ██", "██     ██", " ███████ "],
    "P": ["████████ ", "██     ██", "██     ██", "████████ ", "██       ", "██       ", "██       "],
    "Q": [" ███████ ", "██     ██", "██     ██", "██     ██", "██  ██ ██", "██    ██ ", " █████ ██"],
    "R": ["████████ ", "██     ██", "██     ██", "████████ ", "██   ██  ", "██    ██ ", "██     ██"],
    "S": [" ███████ ", "██     ██", "██       ", " ███████ ", "       ██", "██     ██", " ███████ "],
    "T": ["████████████", "    ██      ", "    ██      ", "    ██      ", "    ██      ", "    ██      ", "    ██      "],
    "U": ["██     ██", "██     ██", "██     ██", "██     ██", "██     ██", "██     ██", " ███████ "],
    "V": ["██     ██", "██     ██", "██     ██", "██     ██", " ██   ██ ", "  ██ ██  ", "   ███   "],
    "W": ["██     ██", "██     ██", "██     ██", "██  █  ██", "██ ███ ██", "████ ████", "███   ███"],
    "X": ["██     ██", " ██   ██ ", "  ██ ██  ", "   ███   ", "  ██ ██  ", " ██   ██ ", "██     ██"],
    "Y": ["██     ██", " ██   ██ ", "  ██ ██  ", "   ███   ", "    ██   ", "    ██   ", "    ██   "],
    "Z": ["████████", "      ██", "     ██ ", "    ██  ", "   ██   ", "  ██    ", "████████"],
    " ": ["   ", "   ", "   ", "   ", "   ", "   ", "   "],
    "!": [" ██ ", " ██ ", " ██ ", " ██ ", " ██ ", "    ", " ██ "],
    "?": [" ██████ ", "██    ██", "      ██", "    ██  ", "   ██   ", "        ", "   ██   "],
    ".": ["   ", "   ", "   ", "   ", "   ", "   ", " █ "],
    ",": ["   ", "   ", "   ", "   ", "   ", " █ ", "█  "],
    "0": [" ████ ", "██  ██", "██  ██", "██  ██", "██  ██", "██  ██", " ████ "],
    "1": [" ██ ", "███ ", " ██ ", " ██ ", " ██ ", " ██ ", "████"],
    "2": [" ████ ", "██  ██", "    ██", "  ███ ", " ██   ", "██    ", "██████"],
    "3": [" ████ ", "██  ██", "    ██", "  ███ ", "    ██", "██  ██", " ████ "],
    "4": ["██  ██", "██  ██", "██  ██", "██████", "    ██", "    ██", "    ██"],
    "5": ["██████", "██    ", "██    ", "█████ ", "    ██", "██  ██", " ████ "],
    "6": [" ████ ", "██    ", "██    ", "█████ ", "██  ██", "██  ██", " ████ "],
    "7": ["██████", "    ██", "   ██ ", "  ██  ", " ██   ", "██    ", "██    "],
    "8": [" ████ ", "██  ██", "██  ██", " ████ ", "██  ██", "██  ██", " ████ "],
    "9": [" ████ ", "██  ██", "██  ██", " █████", "    ██", "    ██", " ████ "],
}

OKÄND = ["▓▓▓", "▓ ▓", "▓▓▓", "▓ ▓", "▓▓▓", "▓ ▓", "▓▓▓"]


def rendrera_text(text):
    rader = [""] * 7
    for bokstav in text.upper():
        mönster = TECKEN.get(bokstav, OKÄND)
        for i in range(7):
            rader[i] += mönster[i] + "  "
    return rader


def färglägg(rader, färgnamn):
    if färgnamn == "Regnbåge":
        resultat = []
        for rad in rader:
            färgad = ""
            ci = 0
            for tecken in rad:
                if tecken != " ":
                    färgad += REGNBÅGE[ci % len(REGNBÅGE)] + tecken + RESET
                    ci += 1
                else:
                    färgad += " "
            resultat.append(färgad)
        return resultat
    else:
        kod = FÄRGER.get(färgnamn, FÄRGER["Vit"])
        return [BOLD + kod + rad + RESET for rad in rader]


def skriv_ut_konst(text, färgnamn):
    rader = rendrera_text(text)
    färgade = färglägg(rader, färgnamn)
    print()
    for rad in färgade:
        print("  " + rad)
    print()


def välj(prompt, alternativ, kan_slumpa=True):
    for i, a in enumerate(alternativ, 1):
        print(f"  \033[90m{i}.\033[0m {a}")
    val = input(f"\033[96m{prompt}\033[0m").strip()
    if not val and kan_slumpa:
        return random.choice(alternativ)
    try:
        idx = int(val) - 1
        if 0 <= idx < len(alternativ):
            return alternativ[idx]
    except ValueError:
        pass
    return random.choice(alternativ)


def main():
    os.system("cls" if os.name == "nt" else "clear")
    print(BOLD + "\033[95m╔══════════════════════════════╗\033[0m")
    print(BOLD + "\033[95m║   🎨  ASCII-KONSTGENERATOR   ║\033[0m")
    print(BOLD + "\033[95m╚══════════════════════════════╝\033[0m")
    print('\033[90mSkriv "avsluta" för att stänga.\033[0m')

    while True:
        text = input("\n\033[96mDin text: \033[0m").strip()
        if not text or text.lower() == "avsluta":
            break

        if len(text) > 12:
            print("\033[93mTips: kort text ser bäst ut (max ~12 tecken)!\033[0m")

        print("\n\033[97mVälj färgtema:\033[0m")
        alla_teman = list(FÄRGER.keys()) + ["Regnbåge"]
        färg = välj("Tema (1–7, Enter = slumpa): ", alla_teman)

        print("\n\033[90m" + "─" * 50 + "\033[0m")
        print(f"\033[90m  Tema: {färg}\033[0m")
        print("\033[90m" + "─" * 50 + "\033[0m")

        skriv_ut_konst(text, färg)

        input("\033[90mTryck Enter för ny text...\033[0m")


    print(BOLD + "\033[95m\nHej då! 🎨\n\033[0m")


if __name__ == "__main__":
    main()
