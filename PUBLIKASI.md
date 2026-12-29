# Publikasi tugas

1. Masuk ke [GitHub](https://github.com/new). Buat repositori **Public** bernama `penguin-ml`. Biarkan kosong, tanpa README, lisensi atau `.gitignore` tambahan.
2. Buka terminal di folder `penguin-ml` yang memiliki direktori `.git`. Gunakan Git for Windows atau GitHub Desktop agar riwayat commit ikut terkirim. Jika memakai terminal, ganti `NAMA_AKUN` pada perintah berikut:

   ```powershell
   git remote add origin https://github.com/NAMA_AKUN/penguin-ml.git
   git push -u origin main
   ```

   Jika memakai GitHub Desktop, sebagai pengganti langkah 1–2 pilih **File → Add local repository**, pilih folder ini, lalu **Publish repository** dan hilangkan centang **Keep this code private**.

3. Masuk ke [Streamlit Community Cloud](https://share.streamlit.io/) dengan GitHub. Pilih **Create app** dan opsi GitHub. Isi repository `NAMA_AKUN/penguin-ml`, branch `main`, file `app.py`. Pilih Python **3.12** di Advanced settings dan klik **Deploy**.
4. Salin URL yang benar dari aplikasi yang sudah berjalan. Edit `README.md` di GitHub dan ganti baris status dengan `[Buka aplikasi](URL_APLIKASI)`. Simpan perubahan.
5. Buka kedua tautan di jendela privat tanpa login. Coba dua contoh di README, periksa grafik lalu kumpulkan tautan repositori dan aplikasi. Pakai tangkapan layar di `demo/` bila koneksi putus saat presentasi.
