import unittest

from polywarphism.game import LordsGame


class GameTests(unittest.TestCase):
    def test_demo_oyun_dokuz_savasci_olusturur(self):
        oyun = LordsGame.demo_oyunu_olustur()
        self.assertEqual(len(list(oyun.dunya.savascilar())), 9)

    def test_otomatik_tur_gunluk_olusturur(self):
        oyun = LordsGame.demo_oyunu_olustur()
        olaylar = oyun.otomatik_tur_oyna()
        self.assertGreaterEqual(len(olaylar), 1)
        self.assertEqual(oyun.tur, 1)

    def test_kazanan_baslangicta_yoktur(self):
        oyun = LordsGame.demo_oyunu_olustur()
        self.assertIsNone(oyun.kazanan())


if __name__ == "__main__":
    unittest.main()
