# Yapay Arı Kolonisi (ABC) Algoritması ile Gezgin Satıcı Problemi (kroA100)

**Grup Adı:** Hata Kodu: Vız404  
**Ders:** Python Programlama Dönem Projesi (KMÜ Veri Bilimi ve Analitiği)  
**Algoritma:** Yapay Arı Kolonisi (Artificial Bee Colony - ABC)  
**Veri Seti:** TSPLIB `kroA100` (100 şehir, kanıtlanmış optimum: `21282`) ve ön testler için `berlin52` (optimum: `7542`)

## Grup Üyeleri
* **Yaren Sağlam** — ABC Algoritması Geliştirme, Ön Testler ve Grafik 1 (En İyi Tur)
* **Bilge Uzuncaköse** — Veri Hazırlama, Mesafe/Hamle Fonksiyonları, ABC Deneyleri ve Grafik 3 (Parametre Karşılaştırması)
* **Büşra Cankaya** — Karşılaştırma Algoritmaları (En Yakın Komşu, NN + 2-opt, Genetik Algoritma), Grafik 2 (Yakınsama) ve Grafik 4 (Yöntem Karşılaştırması)

---

## Proje Dosya Yapısı

```text
HataKoduViz404_YapayAriKolonisi/
├── data/                         # TSPLIB veri setleri (berlin52, kroA100 ve optimal turlar)
├── results/                      # Deney CSV dosyalari ve 4 adet 300 dpi PNG grafik
├── pdf/                          # Literaturde incelenen akademik makale PDF'leri
├── tsp_utils.py                  # Veri okuma, mesafe matrisi, tur uzunlugu, swap ve 2-opt
├── abc_algorithm.py              # Yapay Ari Kolonisi (isci, gozcu, kasif arilar)
├── test_abc.py                   # Berlin52 on testleri
├── experiments.py                # ABC KroA100 deneyleri (10 tohum, 3 limit, swap & 2-opt)
├── analysis.py                   # ABC istatistiksel analiz ve ozet CSV
├── best_tour_plot.py             # Grafik 1: En iyi tur grafigi
├── parameter_plot.py             # Grafik 3: Parametre karsilastirma (boxplot)
├── comparison_algorithms.py      # En Yakin Komsu, NN + 2-opt ve Genetik Algoritma
├── comparison_experiments.py     # Karsilastirma deneyleri ve 4 yontemli ozet tablo
├── convergence_plot.py           # Grafik 2: Yakinsama grafigi
├── comparison_plot.py            # Grafik 4: Yontem karsilastirma grafigi
├── main.py                       # Karsilastirma deneyleri ve Grafik 2 & 4'u tek seferde calistirir
└── README.md
```

---

## Kurulum ve Çalıştırma

### 1. Gereksinimler
Python 3.10+ ve `matplotlib` kütüphanesi:
```bash
pip install matplotlib
```

### 2. Kodları Çalıştırma
Klasör içinde terminal açarak aşağıdaki komutları çalıştırabilirsiniz:

```bash
# Karşılaştırma deneylerini (NN, NN+2-opt, GA) ve Grafik 2 & 4'ü tek seferde çalıştırmak için:
python main.py

# ABC deneylerini sıfırdan çalıştırmak ve analiz etmek için:
python experiments.py
python analysis.py

# Grafik 1 (En İyi Tur) ve Grafik 3 (Parametre Karşılaştırması) için:
python best_tour_plot.py
python parameter_plot.py
```

---

## KroA100 Özet Sonuç Tablosu (Optimum = 21282)

| Yöntem | En İyi | Ortalama | Standart Sapma | Optimumdan Sapma (%) | Ort. Süre (s) |
|---|---:|---:|---:|---:|---:|
| En Yakın Komşu (10 başlangıç) | 25943 | 27077.70 | 866.72 | %27.23 | 0.0002 |
| En Yakın Komşu + 2-opt (10 başlangıç) | 22026 | 22593.40 | 384.38 | %6.16 | 0.0025 |
| Genetik Algoritma (10 tohum, 2000 nesil) | 22412 | 22988.80 | 695.37 | %8.02 | 3.4308 |
| **Yapay Arı Kolonisi (ABC, 2-opt, limit=2000)** | **21946** | **22492.10** | **298.70** | **%5.69** | **2.9835** |
