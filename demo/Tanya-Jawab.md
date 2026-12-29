# Latihan tanya jawab (3 menit)

**Mengapa memakai regresi logistik untuk klasifikasi?**  
Model menghitung skor tiap kelas dari kombinasi empat ukuran. Skor diubah menjadi probabilitas dan kelas dengan nilai terbesar menjadi prediksi. Kata “regresi” pada namanya tidak berarti kita memprediksi berat badan.

**Apa fungsi `stratify=y` dan `random_state=42`?**  
Stratifikasi menjaga proporsi spesies di kedua kelompok. Seed menentukan pengacakan yang dapat diulang. Angka 42 bukan hasil pencarian skor tertinggi.

**Kenapa perlu `StandardScaler`?**  
Massa bernilai ribuan gram, sedangkan kedalaman paruh hanya belasan milimeter. Standardisasi membuat skala fitur sebanding sehingga perbedaan satuan tidak mendominasi penalti pada koefisien model.

**Di bagian mana kebocoran data dicegah?**  
`model.fit(X_latih, y_latih)` menghitung parameter penskalaan dan koefisien hanya dari data latih. Pada `predict(X_uji)`, pipeline memakai parameter yang sudah disimpan.

**Mengapa tidak mengisi dengan median?**  
Dua baris yang dibuang kehilangan seluruh pengukuran fisik. Mengisi semuanya akan menghasilkan profil buatan tanpa pengukuran asli. Menghapus semua baris dengan `sex` kosong justru membuang data yang berguna.

**Apa beda akurasi dengan probabilitas di layar?**  
Akurasi menghitung bagian jawaban benar dari 69 pengamatan uji. Probabilitas adalah perkiraan model untuk satu masukan. Prediksi dengan skor tinggi pun bisa salah.

**Kenapa tidak cukup selalu menebak Adelie?**  
Tebakan itu melewatkan seluruh Chinstrap dan Gentoo. F1-makro memberi bobot sama kepada setiap spesies, sehingga kekurangan tersebut lebih mudah terlihat.
