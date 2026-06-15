"""Oyuncu sınıfları."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List

from .warriors import Savasci


@dataclass
class Oyuncu:
    isim: str
    kaynak: int = 200
    kale_cani: int = 1
    savascilar: List[Savasci] = field(default_factory=list)

    def savasci_uret(self, savasci: Savasci) -> Savasci:
        if self.kaynak < savasci.kaynak:
            raise ValueError(f"{self.isim} için yeterli kaynak yok.")
        self.kaynak -= savasci.kaynak
        savasci.takim = self.isim
        self.savascilar.append(savasci)
        return savasci

    def hayattaki_savascilar(self) -> List[Savasci]:
        return [savasci for savasci in self.savascilar if savasci.hayatta_mi]


class YapayZeka(Oyuncu):
    """Basit yapay zekâ oyuncusu.

    Yapay zekâ demo amaçlı kullanıldığı için kaynak kontrolü oyuncuya göre daha
    esnek tutulmuştur.
    """

    def __init__(self, isim: str = "Yapay Zeka") -> None:
        super().__init__(isim=isim, kaynak=10_000)
