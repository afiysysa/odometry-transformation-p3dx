# Simulasi Odometry dan Transformasi Lintasan Robot P3DX
 Skrip Python terhubung ke simulator CoppeliaSim untuk melacak pergerakan robot P3DX, kemudian menerapkan serangkaian eksperimen rotasi dan translasi pada data lintasan yang telah direkam.



---
![Demo Animasi Proyek](ilustrasi.gif)

## ## Fitur Utama
* **Perhitungan Odometry**: Memperkirakan *pose* robot (posisi x, y, dan orientasi yaw) secara *real-time* hanya berdasarkan data kecepatan sudut dari roda kanan dan kiri.
* **Transformasi Lintasan**: Mengimplementasikan tiga eksperimen transformasi pada seluruh titik lintasan yang direkam:
    1.  **Rotasi Murni**: Memutar lintasan sebesar 90°.
    2.  **Rotasi lalu Translasi**: Memutar lintasan 90°, kemudian menggesernya sejauh (tx=2, ty=3).
    3.  **Translasi lalu Rotasi**: Menggeser lintasan sejauh (tx=2, ty=3), kemudian memutarnya 90°.
* **Plot**: Menghasilkan dua jenis plot menggunakan Matplotlib untuk analisis:
    * **Plot Spasial**: Satu plot perbandingan yang menampilkan 4 lintasan (asli dan 3 hasil transformasi) untuk menunjukkan bahwa urutan operasi transformasi menghasilkan hasil yang berbeda.
    * **Plot Temporal**: Tiga plot terpisah yang menunjukkan data odometry asli (posisi x, y, dan yaw terhadap waktu).
* **Penyimpanan Otomatis**: Secara otomatis menyimpan hasil plot ke dalam file gambar `.png`.

---

## ## Prasyarat
* CoppeliaSim Edu
* Python 3.x
* Library Python: `numpy`, `matplotlib`, `coppeliasim-zmqremoteapi-client`

---

## ## Cara Menjalankan

1.  **Instal Dependensi**
    Buka terminal dan instal semua library yang dibutuhkan:
    ```bash
    pip install numpy matplotlib coppeliasim-zmqremoteapi-client
    ```

2.  **Buka Scene CoppeliaSim**
    Jalankan aplikasi CoppeliaSim dan buka file scene `.ttt` yang berisi robot P3DX dengan nama motor `/rightMotor` dan `/leftMotor`.

3.  **Jalankan Skrip Python**
    Buka terminal baru, navigasi ke direktori tempat Anda menyimpan skrip, lalu jalankan dengan perintah:
    ```bash
    python nama_skrip_anda.py
    ```
4.  **Amati dan Tunggu Hasil**
    * Robot akan bergerak di dalam simulasi selama durasi yang ditentukan di dalam skrip.
    * Setelah selesai, dua jendela plot akan muncul secara otomatis.
    * File gambar dari plot tersebut juga akan tersimpan di folder yang sama.