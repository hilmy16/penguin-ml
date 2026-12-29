# Kenali spesies penguin

Bisakah pelajar membedakan Adelie, Chinstrap, dan Gentoo dari ukuran tubuh? Aplikasi Streamlit ini memprediksi `species` berdasarkan panjang paruh, kedalaman paruh, panjang sirip (mm), serta massa tubuh (g).

**[Buka aplikasi di Streamlit Community Cloud](https://penguin-ml-hilmy16.streamlit.app/)** · [Repositori GitHub](https://github.com/hilmy16/penguin-ml)

## Data dan temuan

[Palmer Penguins](https://allisonhorst.github.io/palmerpenguins/) — Horst, Hill & Gorman (2020), data CC0. [Sumber CSV dan atribusi](data/README.md). Pengamatan dilakukan pada 2007–2009. Tidak ada identitas pribadi.

Data asli berisi 344 baris, 8 kolom dan 0 duplikat. Dua baris tanpa keempat ukuran tubuh dikeluarkan. Kolom `sex` memiliki 11 nilai kosong tetapi tidak digunakan. `island` dan `year` juga tidak diperlukan agar pengguna cukup mengukur tubuh penguin.

| Spesies | Jumlah awal | Panjang paruh (mm) | Kedalaman paruh (mm) | Sirip (mm) | Massa (g) |
|---|---:|---:|---:|---:|---:|
| Adelie | 152 | 38,79 | 18,35 | 189,95 | 3.701 |
| Chinstrap | 68 | 48,83 | 18,42 | 195,82 | 3.733 |
| Gentoo | 124 | 47,50 | 14,98 | 217,19 | 5.076 |

Rata-rata memakai pengukuran yang tersedia. Adelie paling sering diamati dan memiliki paruh terpendek. Panjang paruh rata-rata Chinstrap sekitar 10 mm lebih besar daripada Adelie meski kedalamannya hampir sama. Gentoo memiliki sirip terpanjang dan massa terbesar. Grafik dan pemeriksaan tipe data tersedia di [notebook](notebook/penguin.ipynb).

## Model dan hasil

Sebanyak 342 baris lengkap dibagi menjadi 273 data latih dan 69 data uji (`test_size=0.2`, `stratify=y`, `random_state=42`). `StandardScaler` dan `LogisticRegression` bawaan dilatih bersama dalam `Pipeline` menggunakan data latih saja. Berkas `model/penguin.joblib` dimuat sekali melalui `st.cache_resource`.

**Akurasi uji 100% (69/69), F1-makro 1,00.** Semua 30 Adelie, 14 Chinstrap dan 25 Gentoo pada set uji dikenali dengan benar. F1-makro memberi bobot yang sama untuk setiap spesies. Validasi silang lima lipatan pada data latih menghasilkan rata-rata akurasi **98,17%**. Skor sempurna pada satu pembagian kecil tidak menjamin hasil sempurna pada data baru.

Model hanya mengenali tiga spesies dan belum diuji di luar Kepulauan Palmer. Probabilitas untuk satu pengamatan bukan ukuran akurasi keseluruhan.

## Menjalankan aplikasi

Di Windows dengan Python 3.12, klik dua kali `Jalankan.bat` atau gunakan perintah berikut dari folder proyek:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m streamlit run app.py
```

Di Linux/macOS gunakan `python3.12` dan `.venv/bin/python`. Buka http://localhost:8501. Pelatihan ulang tidak diperlukan. Untuk mengulang analisis, instal `jupyterlab` dengan Python yang sama, jalankan `python -m jupyterlab` dari lingkungan aktif, lalu buka `notebook/penguin.ipynb` dan jalankan semua sel berurutan. Sel terakhir menyimpan ulang model; mulai ulang aplikasi setelahnya.

## Demo 5 menit

| Panjang paruh | Kedalaman | Sirip | Massa | Prediksi |
|---:|---:|---:|---:|---|
| 39,1 | 18,7 | 181 | 3750 | Adelie |
| 49,0 | 18,5 | 195 | 3750 | Chinstrap |
| 47,5 | 15,0 | 217 | 5075 | Gentoo |

Gunakan [slide dengan catatan pembicara](demo/Presentasi.pptx). Saat demo, jalankan contoh lalu buka tab eksplorasi. Cadangan: [Adelie](demo/adelie.png) dan [Gentoo](demo/gentoo.png). Pelajari juga [latihan tanya jawab](demo/Tanya-Jawab.md).
