"""Konsol demo uygulaması."""

from __future__ import annotations

from .game import LordsGame


def main() -> None:
    oyun = LordsGame.demo_oyunu_olustur()
    print("LORDS OF THE POLYWARPHISM")
    print("-" * 32)
    print(oyun.dunya.metin_olarak_goster())

    for _ in range(3):
        print("\n" + "=" * 32)
        for olay in oyun.otomatik_tur_oyna():
            print(olay)
        print("\nDünya:")
        print(oyun.dunya.metin_olarak_goster())
        if oyun.kazanan():
            print(f"Kazanan: {oyun.kazanan()}")
            break


if __name__ == "__main__":
    main()
