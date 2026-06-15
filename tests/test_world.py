import unittest

from polywarphism.warriors import Muhafiz, Okcu
from polywarphism.world import Dunya


class WorldTests(unittest.TestCase):
    def test_savasci_yerlestirir(self):
        dunya = Dunya(4)
        muhafiz = Muhafiz()
        dunya.savasci_yerlestir(muhafiz, (1, 2))
        self.assertEqual(dunya.savasci_getir((1, 2)), muhafiz)
        self.assertEqual(muhafiz.konum, (1, 2))

    def test_dolu_hucreye_yerlestirme_engellenir(self):
        dunya = Dunya(4)
        dunya.savasci_yerlestir(Muhafiz(), (0, 0))
        with self.assertRaises(ValueError):
            dunya.savasci_yerlestir(Okcu(), (0, 0))

    def test_sinir_disina_yerlestirme_engellenir(self):
        dunya = Dunya(4)
        with self.assertRaises(ValueError):
            dunya.savasci_yerlestir(Muhafiz(), (4, 0))


if __name__ == "__main__":
    unittest.main()
