import unittest

from polywarphism.warriors import Atli, Muhafiz, Okcu, Saglikci, Topcu


class WarriorTests(unittest.TestCase):
    def test_muhafiz_sabit_hasar_verir(self):
        saldiran = Muhafiz()
        hedef = Muhafiz()
        hasar = saldiran.saldir(hedef)
        self.assertEqual(hasar, 20)
        self.assertEqual(hedef.can, 60)

    def test_okcu_yuzdesel_hasar_verir(self):
        okcu = Okcu()
        hedef = Muhafiz()
        hasar = okcu.saldir(hedef)
        self.assertEqual(hasar, 48)
        self.assertEqual(hedef.can, 32)

    def test_topcu_hedefi_etkisiz_hale_getirir(self):
        topcu = Topcu()
        hedef = Atli()
        hasar = topcu.saldir(hedef)
        self.assertEqual(hasar, 40)
        self.assertFalse(hedef.hayatta_mi)

    def test_saglikci_can_sinirini_asmaz(self):
        saglikci = Saglikci()
        hedef = Muhafiz()
        hedef.hasar_al(10)
        iyilesme = saglikci.iyilestir(hedef)
        self.assertEqual(iyilesme, 10)
        self.assertEqual(hedef.can, hedef.maksimum_can)


if __name__ == "__main__":
    unittest.main()
