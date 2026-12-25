# optimasi-penempatan-menara-internet

Optimasi penempatan menara BTS dengan MCLP (PuLP): model propagasi COST-231 Hata untuk radius cakupan, maksimisasi populasi terlayani dengan K menara, dan peta cakupan.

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
