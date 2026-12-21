"""Tests für skripte/messung.py. Aufruf: python3 -m unittest skripte/test_messung.py"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import messung  # noqa: E402


class Silben(unittest.TestCase):
    def test_einfache_woerter(self):
        for wort, erwartet in [
            ("Haus", 1), ("Bier", 1), ("Spiel", 1), ("Zoo", 1),
            ("Kaffee", 2), ("neue", 2), ("Eier", 2), ("Mauer", 2),
            ("Euro", 2), ("Ärger", 2), ("Löwe", 2), ("Säule", 2), ("Idee", 2),
            ("Theater", 3), ("Gemeinde", 3), ("Hygiene", 3),
            ("Verständlichkeit", 4), ("Zusammenarbeit", 5),
        ]:
            with self.subTest(wort=wort):
                self.assertEqual(messung.silben(wort), erwartet)

    def test_qu_zaehlt_als_konsonant(self):
        for wort, erwartet in [("Quittung", 2), ("Quelle", 2), ("bequem", 2)]:
            with self.subTest(wort=wort):
                self.assertEqual(messung.silben(wort), erwartet)

    def test_mindestens_eine_silbe(self):
        self.assertEqual(messung.silben("Pst"), 1)


class Saetze(unittest.TestCase):
    def test_abkuerzungen_trennen_keinen_satz(self):
        text = "Das ist gut. Wir gehen z. B. heute ins Kino! Kommst du?"
        self.assertEqual(len(messung.saetze(text)), 3)

    def test_weitere_abkuerzungen(self):
        text = "Es kostet ca. 20 Franken, d. h. wenig. Nr. 5 ist frei, u. a. am Montag."
        self.assertEqual(len(messung.saetze(text)), 2)

    def test_datum_und_ordnungszahl_trennen_keinen_satz(self):
        text = "Am 14. Oktober 2026 hat der Rat entschieden. Das gilt ab 1. Januar. Die 3. Säule bleibt."
        self.assertEqual(len(messung.saetze(text)), 3)

    def test_titel_und_listenpunkte_zaehlen_als_einheit(self):
        text = "# Titel\n\nEin Satz hier. Noch einer.\n\n- Punkt eins\n- Punkt zwei"
        self.assertEqual(len(messung.saetze(text)), 5)

    def test_markdown_wird_entfernt(self):
        einheiten = messung.saetze("## **Fett** und *kursiv*")
        self.assertEqual(einheiten, ["Fett und kursiv"])


class Woerter(unittest.TestCase):
    def test_nur_token_mit_buchstaben(self):
        self.assertEqual(
            messung.woerter("Es kostet CHF 1'000.– pro Jahr (2027)."),
            ["Es", "kostet", "CHF", "pro", "Jahr"],
        )

    def test_bindestrichwoerter_bleiben_ganz(self):
        self.assertEqual(messung.woerter("Die Zwei-Faktor-Anmeldung"), ["Die", "Zwei-Faktor-Anmeldung"])


class Formeln(unittest.TestCase):
    # 7 Wörter, 2 Sätze, 8 Silben; ein Wort mit mehr als 6 Buchstaben (schläft);
    # 6 einsilbige Wörter; kein Wort mit 3 oder mehr Silben.
    TEXT = "Der Hund bellt laut. Die Katze schläft."

    def test_grundzahlen(self):
        m = messung.messen(self.TEXT)
        self.assertEqual(m["woerter"], 7)
        self.assertEqual(m["saetze"], 2)
        self.assertEqual(m["silben"], 8)

    def test_wiener_sachtextformel(self):
        # 0.1935*MS + 0.1672*SL + 0.1297*IW - 0.0327*ES - 0.875
        erwartet = 0.1935 * 0 + 0.1672 * 3.5 + 0.1297 * (100 / 7) - 0.0327 * (600 / 7) - 0.875
        self.assertAlmostEqual(messung.messen(self.TEXT)["wstf1"], erwartet, places=4)

    def test_flesch_amstad(self):
        erwartet = 180 - 3.5 - 58.5 * (8 / 7)
        self.assertAlmostEqual(messung.messen(self.TEXT)["flesch_amstad"], erwartet, places=4)

    def test_wiener_sachtextformel_4(self):
        # 0.2744*MS + 0.2656*SL - 1.693
        self.assertAlmostEqual(messung.messen(self.TEXT)["wstf4"], 0.2656 * 3.5 - 1.693, places=4)

    def test_lix(self):
        erwartet = 3.5 + 100 / 7
        self.assertAlmostEqual(messung.messen(self.TEXT)["lix"], erwartet, places=4)


class Hinweise(unittest.TestCase):
    def test_nominalstil_je_100_woerter(self):
        m = messung.messen("Die Durchführung der Bearbeitung erfolgt.")
        self.assertAlmostEqual(m["nominalstil_je_100"], 40.0)

    def test_satzlaengen_streuung(self):
        m = messung.messen("Eins zwei. Eins zwei drei vier fünf sechs.")
        self.assertEqual(m["satzlaenge_max"], 6)
        self.assertAlmostEqual(m["satzlaenge_mittel"], 4.0)
        self.assertAlmostEqual(m["satzlaenge_sd"], 2.0)

    def test_gedankenstriche_und_listen(self):
        text = "Ein Satz – mit Strich. Noch einer — mit Geviertstrich.\n\n- Punkt\n- Punkt\n\n**fett**"
        m = messung.messen(text)
        self.assertEqual(m["gedankenstriche"], 2)
        self.assertEqual(m["listenpunkte"], 2)
        self.assertEqual(m["fettungen"], 1)

    def test_leerer_text_bricht_nicht(self):
        m = messung.messen("")
        self.assertEqual(m["woerter"], 0)
        self.assertIsNone(m["wstf1"])


class Vergleich(unittest.TestCase):
    VORLAGE = (
        "# 2 Grundlagen\n\n"
        "Nur 18 Prozent der Händler messen das (Muster et al., 2021, S. 42). "
        "Anna Keller sagt: «Der Ruf zählt am meisten.» Zudem wirken bezahlte Beiträge.\n"
    )

    def test_identische_fassung_meldet_keine_abweichung(self):
        v = messung.vergleichen(self.VORLAGE, self.VORLAGE)
        for schluessel in ("quellen_fehlen", "quellen_neu", "zahlen_fehlen", "zahlen_neu", "zitate_veraendert"):
            self.assertEqual(v[schluessel], [], schluessel)
        self.assertEqual(v["saetze_unveraendert"], v["saetze_vorlage"])

    def test_fehlende_quelle_und_zahl(self):
        fassung = "# 2 Grundlagen\n\nWenige Händler messen das. Anna Keller sagt: «Der Ruf zählt am meisten.»\n"
        v = messung.vergleichen(fassung, self.VORLAGE)
        self.assertEqual(v["quellen_fehlen"], ["(Muster et al., 2021, S. 42)"])
        self.assertIn("18", v["zahlen_fehlen"])

    def test_jahr_in_quelle_zaehlt_nicht_als_zahl(self):
        v = messung.vergleichen(self.VORLAGE, self.VORLAGE)
        self.assertNotIn("2026", v["zahlen_fehlen"] + v["zahlen_neu"])

    def test_veraendertes_zitat(self):
        fassung = self.VORLAGE.replace("Der Ruf zählt am meisten.", "Der Ruf zählt.")
        v = messung.vergleichen(fassung, self.VORLAGE)
        self.assertEqual(v["zitate_veraendert"], ["Der Ruf zählt am meisten."])

    def test_listennummern_sind_keine_zahlen(self):
        fassung = self.VORLAGE + "\n1. Erster Punkt\n2. Zweiter Punkt\n"
        v = messung.vergleichen(fassung, self.VORLAGE)
        self.assertEqual(v["zahlen_neu"], [])

    def test_fuelluebergang_und_titel(self):
        fassung = self.VORLAGE.replace("# 2 Grundlagen", "# 2.1 Neue Grundlagen")
        v = messung.vergleichen(fassung, self.VORLAGE)
        self.assertEqual(v["fuelluebergaenge"], {"zudem": 1})
        self.assertNotEqual(v["titel_vorlage"], v["titel_fassung"])

    def test_bericht_trennt_fehlende_und_neue_titel(self):
        fassung = self.VORLAGE + "\n## 2.1 Neu\n\nText.\n"
        bericht = messung.vergleich_bericht(messung.vergleichen(fassung, self.VORLAGE))
        self.assertIn("Neue Überschriften", bericht)
        self.assertNotIn("fehlen oder sind verändert", bericht)

    def test_bericht_nennt_uebernommene_saetze(self):
        bericht = messung.vergleich_bericht(messung.vergleichen(self.VORLAGE, self.VORLAGE))
        self.assertIn("wörtlich übernommen", bericht)
        self.assertIn("Treue: keine Abweichung", bericht)


if __name__ == "__main__":
    unittest.main()
