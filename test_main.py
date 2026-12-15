"""K1 pieņemšanas testi. Izmanto tikai Python standarta bibliotēku."""

import unittest
from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
from unittest.mock import patch

from main import PARAUGI, izveleties_paraugu, main


class ParaugaTests(unittest.TestCase):
    def setUp(self):
        # K2 un K3 vēl nav. To vietā sagatavojam jau aizpildītu sesiju.
        self.sesija = {
            "paraugs": PARAUGI[0],
            "uzdevumi": ["Bibliotēka", "Pulciņš"],
            "atbildes": [25, 15],
        }

    def izvele(self, ievade, katalogs=PARAUGI):
        ekrans = StringIO()
        with patch("builtins.input", return_value=ievade), redirect_stdout(ekrans):
            izveleties_paraugu(self.sesija, katalogs)
        return ekrans.getvalue()

    def test_t1_kontrolpiemers(self):
        self.sesija = {"paraugs": None, "uzdevumi": [], "atbildes": []}
        teksts = self.izvele("1")
        self.assertIn("1. 2023. gads | 1. daļa | 27.3. uzdevums | Procentuālais pieaugums", teksts)
        self.assertIn("Izvēlēts 2023. gada eksāmena 1. daļas 27.3. uzdevums.", teksts)
        self.assertEqual(self.sesija["paraugs"], PARAUGI[0])
        self.assertEqual(self.sesija["uzdevumi"], [])
        self.assertEqual(self.sesija["atbildes"], [])

    def test_t1_visas_rindas(self):
        for nr, paraugs in enumerate(PARAUGI, 1):
            with self.subTest(nr=nr):
                teksts = self.izvele(str(nr))
                self.assertIn(paraugs["tema"], teksts)
                self.assertEqual(self.sesija["paraugs"], paraugs)

    def test_t2_kludaini_numuri(self):
        pirms = deepcopy(self.sesija)
        for ievade in ("", " ", "abc", "0", "-1", "1.5", "5", "9" * 5000):
            with self.subTest(garums=len(ievade)):
                self.assertIn("Ievadiet parauga numuru no saraksta!", self.izvele(ievade))
                self.assertEqual(self.sesija, pirms)

    def test_t2_izvelne_un_atgriesanas(self):
        ekrans = StringIO()
        with patch("builtins.input", side_effect=["7", "", "1", "1", "0"]), redirect_stdout(ekrans):
            main()
        self.assertEqual(ekrans.getvalue().count("Kļūda: šādas izvēles nav!"), 2)
        self.assertIn("Izvēlēts 2023.", ekrans.getvalue())

    def test_t3_trukst_lauka(self):
        pirms = deepcopy(self.sesija)
        for lauks in PARAUGI[1]:
            with self.subTest(lauks=lauks):
                bojats = PARAUGI[1].copy()
                del bojats[lauks]
                teksts = self.izvele("1", [bojats])
                self.assertIn("Parauga dati nav pilnīgi vai nav derīgi. Izvēlieties citu paraugu!", teksts)
                self.assertEqual(self.sesija, pirms)

    def test_t3_neatbilstosi_dati(self):
        pirms = deepcopy(self.sesija)
        for labojums in ({"gads": 2020}, {"numurs": "99"}, {"prasme": " "},
                         {"formula": "ceturtais"}, {"formula": "nav"},
                         {"sablons": "Doti {a} un {c}."}, {"sablons": "Dots {a}."}):
            with self.subTest(labojums=labojums):
                bojats = PARAUGI[2].copy()
                bojats.update(labojums)
                self.assertIn("Parauga dati nav pilnīgi", self.izvele("1", [bojats]))
                self.assertEqual(self.sesija, pirms)

    def test_t8_atkartota_izvele(self):
        self.izvele("1")
        self.assertEqual(self.sesija, {"paraugs": PARAUGI[0], "uzdevumi": [], "atbildes": []})

    def test_t8_parauga_maina(self):
        self.izvele("4")
        self.assertEqual(self.sesija, {"paraugs": PARAUGI[3], "uzdevumi": [], "atbildes": []})

    def test_t9_k1_bez_tikla(self):
        with patch("socket.socket", side_effect=AssertionError("Tīkla pieprasījums")):
            self.assertIn("Izvēlēts 2023.", self.izvele("1"))

    def test_rezervetas_komandas(self):
        ekrans = StringIO()
        with patch("builtins.input", side_effect=["2", "3", "0"]), redirect_stdout(ekrans):
            main()
        self.assertEqual(ekrans.getvalue().count("Šī funkcija vēl nav pieejama."), 2)


if __name__ == "__main__":
    unittest.main()
