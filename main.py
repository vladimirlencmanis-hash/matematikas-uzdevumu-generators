"""9. klases matemātikas eksāmena parauga izvēle (K1)."""

# Katram pārbaudītajam avotam atbilst konkrēta formula un PDF lappuse.
# Atslēga ir (gads, daļa, uzdevuma numurs).
AVOTI = {
    (2023, 1, "27.3"): ("pieaugums", "https://www.viaa.gov.lv/lv/media/22476/download?attachment=#page=8"),
    (2022, 1, "15"): ("kvadrati", "https://www.viaa.gov.lv/lv/media/22797/download?attachment=#page=2"),
    (2024, 1, "6.1"): ("diference", "https://www.viaa.gov.lv/lv/media/22431/download?attachment=#page=3"),
    (2025, 1, "5.2"): ("ceturtais", "https://www.viaa.gov.lv/lv/media/44481/download?attachment=#page=3"),
}

# Formulas ir apraksti turpmākajam darbam. K1 neveic aprēķinus.
FORMULAS = {
    "pieaugums": "p = 100 × (b − a) / a",
    "kvadrati": "a − x² = (√a − x)(√a + x)",
    "diference": "d = b − a",
    "ceturtais": "a₄ = a + 3 × b",
}

# Komplektu skaitļu secība atbilst šablona laukiem a un b.
PARAUGI = [
    {
        "gads": 2023, "dala": 1, "numurs": "27.3",
        "tema": "Procentuālais pieaugums",
        "prasme": "Aprēķināt pieaugumu procentos pret sākotnējo vērtību.",
        "formula": "pieaugums",
        "sablons": "Skaits pieauga no {a} līdz {b}. Par cik procentiem tas pieauga?",
        "ierobezojumi": "Pozitīvi veseli a un b, b > a, 100 × (b − a) dalās ar a.",
        "originals": (100, 132),
        "komplekti": [(80, 100), (60, 69)],
    },
    {
        "gads": 2022, "dala": 1, "numurs": "15",
        "tema": "Kvadrātu starpība",
        "prasme": "Sadalīt kvadrātu starpību reizinātājos.",
        "formula": "kvadrati",
        "sablons": "Sadali reizinātājos izteiksmi {a} − x².",
        "ierobezojumi": "a ir pozitīva vesela skaitļa kvadrāts.",
        "originals": (9,),
        "komplekti": [(16,), (25,)],
    },
    {
        "gads": 2024, "dala": 1, "numurs": "6.1",
        "tema": "Aritmētiskās progresijas diference",
        "prasme": "Noteikt diferenci no diviem secīgiem locekļiem.",
        "formula": "diference",
        "sablons": "Aritmētiskās progresijas pirmie locekļi ir {a} un {b}. Nosaki diferenci.",
        "ierobezojumi": "Pozitīvi veseli a un b, b > a.",
        "originals": (7, 12),
        "komplekti": [(4, 10), (8, 15)],
    },
    {
        "gads": 2025, "dala": 1, "numurs": "5.2",
        "tema": "Aritmētiskās progresijas ceturtais loceklis",
        "prasme": "Noteikt ceturto locekli pēc pirmā locekļa un pieauguma.",
        "formula": "ceturtais",
        "sablons": "Virknes pirmais loceklis ir {a}. Katrs nākamais ir par {b} lielāks. Nosaki ceturto locekli.",
        "ierobezojumi": "Pirmais loceklis a un diference b ir pozitīvi veseli skaitļi.",
        "originals": (3, 2),
        "komplekti": [(5, 4), (7, 3)],
    },
]


def derigs_paraugs(paraugs):
    """Pārbauda kataloga ierakstu lokāli, neatverot saiti internetā."""
    for lauks in ("numurs", "tema", "prasme", "sablons", "formula", "ierobezojumi"):
        vertiba = paraugs.get(lauks)
        if not isinstance(vertiba, str) or not vertiba.strip():
            return False

    if type(paraugs.get("gads")) is not int or type(paraugs.get("dala")) is not int:
        return False

    avots = (paraugs["gads"], paraugs["dala"], paraugs["numurs"])
    if avots not in AVOTI:
        return False
    formulas_id, saite = AVOTI[avots]
    if not saite or paraugs["formula"] != formulas_id or not FORMULAS.get(formulas_id):
        return False

    # Kvadrātu starpībai vajag vienu skaitli, pārējiem paraugiem divus.
    lauki = ("{a}",) if formulas_id == "kvadrati" else ("{a}", "{b}")
    originals = paraugs.get("originals")
    if not isinstance(originals, tuple) or len(originals) != len(lauki):
        return False
    if not isinstance(paraugs.get("komplekti"), list):
        return False

    atlikums = paraugs["sablons"]
    for lauks in lauki:
        if lauks not in atlikums:
            return False
        atlikums = atlikums.replace(lauks, "")
    # Atlikušās figūriekavas norāda uz nezināmu vai nepabeigtu lauku.
    return "{" not in atlikums and "}" not in atlikums and bool(atlikums.strip())


def izveleties_paraugu(sesija, paraugi):
    print("Derīga izvēle dzēsīs iepriekšējos uzdevumus un atbildes.")
    for nr, ieraksts in enumerate(paraugi, start=1):
        print(f"{nr}. {ieraksts.get('gads', '?')}. gads | "
              f"{ieraksts.get('dala', '?')}. daļa | "
              f"{ieraksts.get('numurs', '?')}. uzdevums | {ieraksts.get('tema', '?')}")

    ievade = input("Parauga numurs: ").strip()
    # Salīdzinām ar redzamajiem numuriem. Arī ļoti garš teksts nerada kļūdu.
    if ievade not in [str(nr) for nr in range(1, len(paraugi) + 1)]:
        print("Ievadiet parauga numuru no saraksta!")
        return

    # Lietotājs skaita no 1, Python saraksta indeksi sākas ar 0.
    paraugs = paraugi[int(ievade) - 1]
    if not derigs_paraugs(paraugs):
        print("Parauga dati nav pilnīgi vai nav derīgi. Izvēlieties citu paraugu!")
        return

    # Sesiju mainām tikai pēc visām pārbaudēm, arī izvēloties to pašu rindu.
    sesija["paraugs"] = paraugs
    sesija["uzdevumi"] = []
    sesija["atbildes"] = []
    print(f"Izvēlēts {paraugs['gads']}. gada eksāmena {paraugs['dala']}. "
          f"daļas {paraugs['numurs']}. uzdevums.")


def main():
    sesija = {"paraugs": None, "uzdevumi": [], "atbildes": []}
    print("Pēc darba beigām sesijas dati netiks saglabāti.")
    while True:
        print("1 – Izvēlēties paraugu")
        print("2 – Ģenerēt divus uzdevumus")
        print("3 – Atbildes skolotājam")
        print("0 – Beigt darbu")
        komanda = input("Izvēle: ").strip()
        if komanda == "0":
            break
        elif komanda == "1":
            izveleties_paraugu(sesija, PARAUGI)
        elif komanda in ("2", "3"):
            print("Šī funkcija vēl nav pieejama.")
        else:
            print("Kļūda: šādas izvēles nav!")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nDarbs pabeigts.")
