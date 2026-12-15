"""9. klases matemātikas eksāmena parauga izvēle (K1)."""

from dati import AVOTI, FORMULAS, PARAUGI


def derigs_paraugs(paraugs):
    """Atgriež True tikai tad, ja parauga dati ir pilnīgi un savstarpēji atbilst."""
    # get ļauj pārbaudīt arī ierakstu, kuram trūkst kāda lauka.
    for lauks in ("numurs", "tema", "prasme", "sablons", "formula", "ierobezojumi"):
        teksts = paraugs.get(lauks)
        if not isinstance(teksts, str) or not teksts.strip():
            return False

    # Avotu meklējam vietējā tabulā pēc gada, daļas un uzdevuma numura.
    gads = paraugs.get("gads")
    dala = paraugs.get("dala")
    if type(gads) is not int or type(dala) is not int:
        return False

    avots = (gads, dala, paraugs["numurs"])
    if avots not in AVOTI:
        return False
    formula, saite = AVOTI[avots]
    if not saite or formula != paraugs["formula"] or not FORMULAS.get(formula):
        return False

    # Kvadrātu starpībai vajag tikai a. Pārējiem paraugiem vajag arī b.
    lauki = ["{a}"]
    if formula != "kvadrati":
        lauki.append("{b}")

    originals = paraugs.get("originals")
    if not isinstance(originals, tuple) or len(originals) != len(lauki):
        return False
    if not isinstance(paraugs.get("komplekti"), list):
        return False

    # Noņemam zināmos laukus. Jāpaliek tekstam bez liekām figūriekavām.
    teksts = paraugs["sablons"]
    for lauks in lauki:
        if lauks not in teksts:
            return False
        teksts = teksts.replace(lauks, "")
    return teksts.strip() != "" and "{" not in teksts and "}" not in teksts


def izveleties_paraugu(sesija, paraugi):
    """Parāda sarakstu un maina sesiju tikai pēc derīgas izvēles."""
    print("Derīga izvēle dzēsīs iepriekšējos uzdevumus un atbildes.")
    # Rindas numuru glabājam kā tekstu, jo input arī atgriež tekstu.
    rindas = {}
    for nr, ieraksts in enumerate(paraugi, start=1):
        rindas[str(nr)] = ieraksts
        print(f"{nr}. {ieraksts.get('gads', '?')}. gads | "
              f"{ieraksts.get('dala', '?')}. daļa | "
              f"{ieraksts.get('numurs', '?')}. uzdevums | {ieraksts.get('tema', '?')}")

    numurs = input("Parauga numurs: ").strip()
    if numurs not in rindas:
        print("Ievadiet parauga numuru no saraksta!")
        return

    paraugs = rindas[numurs]
    if not derigs_paraugs(paraugs):
        print("Parauga dati nav pilnīgi vai nav derīgi. Izvēlieties citu paraugu!")
        return

    # Arī atkārtota tās pašas rindas izvēle dzēš vecos uzdevumus un atbildes.
    sesija["paraugs"] = paraugs
    sesija["uzdevumi"] = []
    sesija["atbildes"] = []
    print(f"Izvēlēts {paraugs['gads']}. gada eksāmena {paraugs['dala']}. "
          f"daļas {paraugs['numurs']}. uzdevums.")


def main():
    # Sesiju izveidojam pirms cikla, lai izvēle saglabātos starp komandām.
    sesija = {"paraugs": None, "uzdevumi": [], "atbildes": []}
    print("Pēc darba beigām sesijas dati netiks saglabāti.")
    while True:
        print("1 – Izvēlēties paraugu")
        print("2 – Ģenerēt divus uzdevumus")
        print("3 – Atbildes skolotājam")
        print("0 – Beigt darbu")
        komanda = input("Izvēle: ").strip()
        if komanda == "0":
            return
        elif komanda == "1":
            izveleties_paraugu(sesija, PARAUGI)
        elif komanda in ("2", "3"):
            print("Šī funkcija vēl nav pieejama.")
        else:
            print("Kļūda: šādas izvēles nav!")


# Testi var importēt funkcijas, nepalaižot izvēlni.
if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nDarbs pabeigts.")
