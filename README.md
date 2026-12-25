# optimasi-penempatan-menara-internet

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Digital%2C%20NLP%20%26%20Keamanan-A855F7?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Optimasi penempatan menara BTS dengan MCLP (PuLP): model propagasi COST-231 Hata untuk radius cakupan, maksimisasi populasi terlayani dengan K menara, dan peta cakupan.

![Preview optimasi-penempatan-menara-internet](assets/preview.png)

## Struktur Proyek

```
optimasi-penempatan-menara-internet/
├── .gitignore
├── requirements.txt
├── data/
│   ├── village_coords.csv
├── src/
│   ├── coverage_map.py
│   ├── mclp_bts.py
│   ├── propagation_loss.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/propagation_loss.py
python src/mclp_bts.py
python src/coverage_map.py
```

Peta cakupan tersimpan di `peta_coverage_bts.png`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
