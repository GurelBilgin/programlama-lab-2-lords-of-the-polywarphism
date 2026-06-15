"""Oyun dünyası ve ızgara işlemleri."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Optional, Tuple

from .warriors import Position, Savasci


@dataclass
class Dunya:
    boyut: int = 16
    hucreler: Dict[Position, Savasci] = field(default_factory=dict)

    def sinirda_mi(self, konum: Position) -> bool:
        x, y = konum
        return 0 <= x < self.boyut and 0 <= y < self.boyut

    def bos_mu(self, konum: Position) -> bool:
        return konum not in self.hucreler

    def savasci_yerlestir(self, savasci: Savasci, konum: Position) -> None:
        if not self.sinirda_mi(konum):
            raise ValueError("Savaşçı dünya sınırlarının dışına yerleştirilemez.")
        if not self.bos_mu(konum):
            raise ValueError("Seçilen konum dolu.")
        self.hucreler[konum] = savasci
        savasci.konum = konum

    def savasci_tasi(self, savasci: Savasci, yeni_konum: Position) -> None:
        if savasci.konum is None:
            raise ValueError("Savaşçı henüz dünyaya yerleştirilmemiş.")
        if not self.sinirda_mi(yeni_konum):
            raise ValueError("Yeni konum dünya sınırlarının dışında.")
        if not self.bos_mu(yeni_konum):
            raise ValueError("Yeni konum dolu.")
        del self.hucreler[savasci.konum]
        self.hucreler[yeni_konum] = savasci
        savasci.konum = yeni_konum

    def savasci_getir(self, konum: Position) -> Optional[Savasci]:
        return self.hucreler.get(konum)

    def savasci_sil(self, savasci: Savasci) -> None:
        if savasci.konum is not None and savasci.konum in self.hucreler:
            del self.hucreler[savasci.konum]
        savasci.konum = None

    def olenleri_temizle(self) -> None:
        for savasci in list(self.hucreler.values()):
            if not savasci.hayatta_mi:
                self.savasci_sil(savasci)

    def savascilar(self) -> Iterable[Savasci]:
        return list(self.hucreler.values())

    def matris_olarak_goster(self) -> List[List[str]]:
        matris = [["." for _ in range(self.boyut)] for _ in range(self.boyut)]
        for (x, y), savasci in self.hucreler.items():
            matris[y][x] = savasci.sembol
        return matris

    def metin_olarak_goster(self) -> str:
        return "\n".join(" ".join(satir) for satir in self.matris_olarak_goster())
