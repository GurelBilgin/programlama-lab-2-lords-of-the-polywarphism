"""Savaşçı sınıfları.

Bu modül projedeki temel polimorfizm örneğini içerir. Her savaşçı aynı
arayüze sahiptir; ancak `saldir` veya `iyilestir` davranışı sınıfa göre değişir.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional, Tuple

Position = Tuple[int, int]


@dataclass
class Savasci:
    """Tüm savaşçılar için temel sınıf."""

    isim: str
    kaynak: int
    maksimum_can: int
    saldiri_menzili: int
    sembol: str
    takim: Optional[str] = None
    konum: Optional[Position] = None
    can: int = field(init=False)

    def __post_init__(self) -> None:
        self.can = self.maksimum_can

    @property
    def hayatta_mi(self) -> bool:
        return self.can > 0

    def mesafe(self, hedef: "Savasci") -> int:
        """İki savaşçı arasındaki kare ızgara mesafesini hesaplar."""
        if self.konum is None or hedef.konum is None:
            raise ValueError("Mesafe hesaplamak için iki savaşçının da konumu olmalıdır.")
        return max(abs(self.konum[0] - hedef.konum[0]), abs(self.konum[1] - hedef.konum[1]))

    def menzilde_mi(self, hedef: "Savasci") -> bool:
        return self.mesafe(hedef) <= self.saldiri_menzili

    def hasar_al(self, miktar: int) -> int:
        """Savaşçının canını azaltır ve verilen gerçek hasarı döndürür."""
        if miktar < 0:
            raise ValueError("Hasar miktarı negatif olamaz.")
        onceki_can = self.can
        self.can = max(0, self.can - miktar)
        return onceki_can - self.can

    def can_kazan(self, miktar: int) -> int:
        """Savaşçıyı iyileştirir ve kazanılan gerçek canı döndürür."""
        if miktar < 0:
            raise ValueError("İyileştirme miktarı negatif olamaz.")
        onceki_can = self.can
        self.can = min(self.maksimum_can, self.can + miktar)
        return self.can - onceki_can

    def saldir(self, hedef: "Savasci") -> int:
        """Alt sınıflar tarafından ezilmesi beklenen saldırı metodu."""
        raise NotImplementedError("Her savaşçı kendi saldırı davranışını tanımlamalıdır.")


class Muhafiz(Savasci):
    def __init__(self) -> None:
        super().__init__(isim="Muhafız", kaynak=10, maksimum_can=80, saldiri_menzili=1, sembol="M")

    def saldir(self, hedef: Savasci) -> int:
        return hedef.hasar_al(20)


class Okcu(Savasci):
    def __init__(self) -> None:
        super().__init__(isim="Okçu", kaynak=20, maksimum_can=30, saldiri_menzili=2, sembol="O")

    def saldir(self, hedef: Savasci) -> int:
        hasar = max(1, round(hedef.can * 0.60))
        return hedef.hasar_al(hasar)


class Topcu(Savasci):
    def __init__(self) -> None:
        super().__init__(isim="Topçu", kaynak=50, maksimum_can=30, saldiri_menzili=2, sembol="T")

    def saldir(self, hedef: Savasci) -> int:
        return hedef.hasar_al(hedef.can)


class Atli(Savasci):
    def __init__(self) -> None:
        super().__init__(isim="Atlı", kaynak=30, maksimum_can=40, saldiri_menzili=3, sembol="A")

    def saldir(self, hedef: Savasci) -> int:
        return hedef.hasar_al(30)


class Saglikci(Savasci):
    def __init__(self) -> None:
        super().__init__(isim="Sağlıkçı", kaynak=10, maksimum_can=100, saldiri_menzili=2, sembol="S")

    def saldir(self, hedef: Savasci) -> int:
        """Sağlıkçı düşmana saldırmaz; bu metod polimorfik uyum için vardır."""
        return 0

    def iyilestir(self, hedef: Savasci) -> int:
        iyilesme = max(1, round(hedef.maksimum_can * 0.50))
        return hedef.can_kazan(iyilesme)
