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

# Katrs paraugs ir vārdnīca. Lauks 'originals' glabā eksāmena skaitļus.
# 'komplekti' glabā jaunos skaitļus tādā pašā secībā kā šablona {a} un {b}.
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
