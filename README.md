# Lords of the Polywarphism

Bu proje, **BLM232 / YZM228 Programlama Lab II** dersi kapsamında geliştirilen nesne yönelimli bir Python oyun prototipidir. Projede savaşçı sınıfları üzerinden **kalıtım**, **metot ezme**, **polimorfizm**, **sınıf tasarımı** ve **modüler proje yapısı** gösterilmektedir.

Orijinal tek dosyalı sürüm, GitHub üzerinde daha okunabilir ve sürdürülebilir olması için modüler yapıya ayrılmıştır.

## Özellikler

- Python ve Pygame tabanlı ızgara oyun arayüzü
- `Savasci` temel sınıfından türeyen farklı savaşçı türleri
- Muhafız, Okçu, Topçu, Atlı ve Sağlıkçı karakterleri
- Oyuncu ve yapay zekâ oyuncusu sınıfları
- 16x16 oyun dünyası
- Savaşçı yerleştirme, hedef seçme, hasar verme ve iyileştirme mantığı
- Konsol üzerinden demo çalıştırma
- Birim testleri ile temel oyun kurallarını doğrulama

## Proje Yapısı

```text
programlama-lab-2-lords-of-the-polywarphism/
│
├── README.md
├── requirements.txt
├── pyproject.toml
├── .gitignore
│
├── src/
│   └── polywarphism/
│       ├── __init__.py
│       ├── warriors.py
│       ├── player.py
│       ├── world.py
│       ├── game.py
│       ├── cli.py
│       └── pygame_app.py
│
└── tests/
    ├── test_game.py
    ├── test_warriors.py
    └── test_world.py
```

## Savaşçı Sınıfları

| Sınıf | Can | Kaynak | Menzil | Etki |
|---|---:|---:|---:|---|
| Muhafız | 80 | 10 | 1 | Yakındaki hedefe sabit hasar verir. |
| Okçu | 30 | 20 | 2 | Hedefin mevcut canının belirli oranı kadar hasar verir. |
| Topçu | 30 | 50 | 2 | Hedefi tek saldırıda etkisiz hâle getirir. |
| Atlı | 40 | 30 | 3 | Uzak hedeflere sabit hasar verir. |
| Sağlıkçı | 100 | 10 | 2 | Dost birimi iyileştirir. |

## Kurulum

Önce projeyi klonlayın:

```bash
git clone https://github.com/GurelBilgin/programlama-lab-2-lords-of-the-polywarphism.git
cd programlama-lab-2-lords-of-the-polywarphism
```

Bağımlılıkları kurun:

```bash
python -m pip install -r requirements.txt
python -m pip install -e .
```

## Çalıştırma

Pygame arayüzüyle çalıştırmak için:

```bash
python -m polywarphism.pygame_app
```

Konsol demosu için:

```bash
python -m polywarphism.cli
```

## Kontroller

Pygame ekranında:

| Tuş | İşlev |
|---|---|
| Space | Bir otomatik tur ilerletir. |
| R | Oyunu sıfırlar. |
| Esc | Oyundan çıkar. |

## Testler

Birim testlerini çalıştırmak için:

```bash
python -m unittest discover -s tests -v
```

## Kullanılan Kavramlar

- Sınıf ve nesne kullanımı
- Kalıtım
- Polimorfizm
- Metot ezme
- Dataclass yapısı
- Modüler Python proje yapısı
- Basit oyun döngüsü
- Birim testi

## Hazırlayan

- Gürel Bilgin
