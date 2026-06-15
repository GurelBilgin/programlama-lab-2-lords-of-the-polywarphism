"""Oyun akışı ve demo kuralları."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional

from .player import Oyuncu, YapayZeka
from .warriors import Atli, Muhafiz, Okcu, Saglikci, Savasci, Topcu
from .world import Dunya


@dataclass
class LordsGame:
    dunya: Dunya = field(default_factory=lambda: Dunya(16))
    oyuncular: List[Oyuncu] = field(default_factory=list)
    tur: int = 0
    olay_gunlugu: List[str] = field(default_factory=list)

    @classmethod
    def demo_oyunu_olustur(cls) -> "LordsGame":
        oyun = cls()
        oyuncu1 = Oyuncu("Oyuncu 1")
        oyuncu2 = Oyuncu("Oyuncu 2")
        yapay_zeka = YapayZeka()
        oyun.oyuncular = [oyuncu1, oyuncu2, yapay_zeka]

        yerlestirmeler = [
            (oyuncu1, Muhafiz(), (0, 0)),
            (oyuncu1, Okcu(), (1, 1)),
            (oyuncu1, Atli(), (2, 2)),
            (oyuncu2, Muhafiz(), (15, 15)),
            (oyuncu2, Topcu(), (14, 14)),
            (oyuncu2, Okcu(), (13, 13)),
            (yapay_zeka, Muhafiz(), (0, 15)),
            (yapay_zeka, Atli(), (1, 14)),
            (yapay_zeka, Saglikci(), (2, 14)),
        ]

        for oyuncu, savasci, konum in yerlestirmeler:
            uretilen = oyuncu.savasci_uret(savasci)
            oyun.dunya.savasci_yerlestir(uretilen, konum)

        oyun.olay_gunlugu.append("Demo oyun oluşturuldu.")
        return oyun

    def dusmanlar(self, savasci: Savasci) -> List[Savasci]:
        return [
            hedef
            for hedef in self.dunya.savascilar()
            if hedef.takim != savasci.takim and hedef.hayatta_mi
        ]

    def dostlar(self, savasci: Savasci) -> List[Savasci]:
        return [
            hedef
            for hedef in self.dunya.savascilar()
            if hedef.takim == savasci.takim and hedef is not savasci and hedef.hayatta_mi
        ]

    def en_yakin_dusman(self, savasci: Savasci) -> Optional[Savasci]:
        adaylar = self.dusmanlar(savasci)
        if not adaylar:
            return None
        return min(adaylar, key=lambda hedef: savasci.mesafe(hedef))

    def iyilesecek_dost(self, savasci: Saglikci) -> Optional[Savasci]:
        adaylar = [
            dost
            for dost in self.dostlar(savasci)
            if dost.can < dost.maksimum_can and savasci.menzilde_mi(dost)
        ]
        if not adaylar:
            return None
        return min(adaylar, key=lambda dost: dost.can)

    def otomatik_tur_oyna(self) -> List[str]:
        """Basit otomatik tur oynatır.

        Her canlı birim sırayla hedefini seçer. Sağlıkçı önce dost iyileştirmeye
        çalışır. Diğer birimler menzil içindeki en yakın düşmana saldırır.
        """
        self.tur += 1
        tur_olaylari: List[str] = [f"{self.tur}. tur başladı."]

        for savasci in list(self.dunya.savascilar()):
            if not savasci.hayatta_mi:
                continue

            if isinstance(savasci, Saglikci):
                dost = self.iyilesecek_dost(savasci)
                if dost is not None:
                    miktar = savasci.iyilestir(dost)
                    tur_olaylari.append(f"{savasci.takim} {savasci.isim}, {dost.isim} birimini {miktar} can iyileştirdi.")
                    continue

            hedef = self.en_yakin_dusman(savasci)
            if hedef is None:
                continue
            if savasci.menzilde_mi(hedef):
                hasar = savasci.saldir(hedef)
                tur_olaylari.append(f"{savasci.takim} {savasci.isim}, {hedef.takim} {hedef.isim} hedefine {hasar} hasar verdi.")
                if not hedef.hayatta_mi:
                    tur_olaylari.append(f"{hedef.takim} {hedef.isim} etkisiz hâle geldi.")
            else:
                tur_olaylari.append(f"{savasci.takim} {savasci.isim} için hedef menzil dışında.")

            self.dunya.olenleri_temizle()

        self.olay_gunlugu.extend(tur_olaylari)
        return tur_olaylari

    def kazanan(self) -> Optional[str]:
        aktif_takimlar = {savasci.takim for savasci in self.dunya.savascilar() if savasci.hayatta_mi}
        if len(aktif_takimlar) == 1:
            return next(iter(aktif_takimlar))
        return None
