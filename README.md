# Image Processing Toolkit

Aplikasi pengolahan citra digital berbasis Python, Streamlit, dan OpenCV. Aplikasi menyediakan 15 fitur pengolahan citra dengan antarmuka interaktif melalui halaman beranda, galeri gambar (termasuk pustaka citra uji dan unggah berkas), kamera real-time, serta dokumentasi fitur. Lengkap dengan visualisasi citra asli, citra hasil, histogram, opsi nama file kustom saat mengunduh hasil PNG.

## Kelompok 11
Anggota Kelompok:
1. Muhammad Rifty Alfattah (123240093)
2. Muhammad Atallah Alfa Dzaky (123240105)
3. Fiernaz Ingga Pratama (123240128)
4. Abyaz Affanzaky Shanahan (123240130)

## 1. Persyaratan Sistem

Pastikan perangkat sudah memiliki:

- Python 3.10 atau lebih baru.
- pip (Python Package Installer).
- Browser seperti Google Chrome atau Microsoft Edge.
- Koneksi internet untuk instalasi library (dan akses kamera jika menggunakan mode kamera real-time).

## 2. Struktur Proyek

Pastikan struktur folder proyek seperti berikut:

```text
Image_Processing_Toolkit/
│
├── .streamlit/
├── assets/
│   ├── style.css
│   ├── pustaka/         // berisi gambar pustaka citra uji untuk dipilih di modal galeri
│   └── beranda/         // berisi gambar before-after untuk pratinjau fitur di beranda
├── docs/
│   └── PRD_Aplikasi_Pengolahan_Citra.md
├── fitur/
│   ├── __init__.py
│   ├── grayscale.py
│   ├── brightness.py
│   ├── contrast.py
│   ├── negative.py
│   ├── thresholding.py
│   ├── thresholding_double.py
│   ├── noise.py
│   ├── smoothing.py
│   ├── sharpening.py
│   ├── edge_detection.py
│   ├── emboss.py
│   ├── convolution.py
│   ├── equalization.py
│   ├── mirroring.py
│   └── rotation.py
├── .gitignore
├── app.py
├── home.py
├── galery.py
├── realtime.py
├── documentation.py
├── utils.py
└── requirements.txt
```

## 3. Clone Repository

Buka terminal, kemudian jalankan perintah berikut:

```bash
git clone <URL_REPOSITORY>
```

Masuk ke direktori proyek:

```bash
cd Image_Processing_Toolkit
```

Ganti `<URL_REPOSITORY>` dengan URL repository GitHub yang digunakan.

Jika proyek sudah diunduh sebelumnya, cukup buka terminal pada direktori proyek.

## 4. Konfigurasi Requirements

Buka file `requirements.txt`, kemudian pastikan berisi library berikut:

```text
streamlit
opencv-python-headless
numpy
matplotlib
streamlit-webrtc
av
```

Keterangan:

| Library | Fungsi |
|---|---|
| Streamlit | Membuat antarmuka aplikasi web |
| OpenCV (`opencv-python-headless`) | Melakukan pemrosesan citra digital |
| NumPy | Operasi array dan matriks |
| Matplotlib | Membuat visualisasi histogram |
| Streamlit-WebRTC | Streaming video kamera secara real-time di browser |
| PyAV (`av`) | Konversi dan penanganan frame video kamera |

## 5. Instalasi Library

Pastikan Python dan pip sudah terpasang.

Perbarui pip terlebih dahulu:

```bash
python -m pip install --upgrade pip
```

Kemudian instal seluruh library:

```bash
python -m pip install -r requirements.txt
```

Tunggu sampai proses instalasi selesai.

**Catatan:** Pada beberapa sistem, perintah `python` dapat diganti dengan `python3`.

## 6. Verifikasi Instalasi

Pastikan seluruh library berhasil terpasang dengan menjalankan:

```bash
python -c "import streamlit, cv2, numpy, matplotlib, streamlit_webrtc, av; print('Semua library berhasil diimpor')"
```

Jika berhasil, terminal akan menampilkan:

```text
Semua library berhasil diimpor
```

## 7. Menjalankan Aplikasi

Pastikan terminal berada di direktori utama proyek.

Jalankan aplikasi menggunakan perintah:

```bash
python -m streamlit run app.py
```

Setelah berhasil, Streamlit akan menampilkan alamat aplikasi:

```text
Local URL: http://localhost:8501
```

Buka alamat tersebut melalui browser:

http://localhost:8501

Aplikasi pengolahan citra siap digunakan.

## 8. Menggunakan Aplikasi

Langkah penggunaan aplikasi:

1. Buka aplikasi dan navigasikan ke menu **Galeri** atau **Kamera Langsung** (atau baca penjelasan algoritma di **Dokumentasi**).
2. Di halaman **Galeri**, pilih gambar dari **Pustaka** atau unggah gambar sendiri (JPG/PNG), lalu pilih salah satu dari 15 fitur pengolahan citra.
3. Atur parameter pengolahan melalui panel kontrol di halaman utama jika fitur menyediakan slider atau pilihan.
4. Amati perbandingan citra asli dan citra hasil.
5. Perhatikan histogram untuk melihat distribusi intensitas piksel (atau perbarui histogram real-time pada mode kamera langsung).
6. Atur nama file hasil (opsional) dan klik tombol **Simpan Hasil** untuk mengunduh hasil pengolahan dalam format PNG.

## 9. Menghentikan Aplikasi

Untuk menghentikan aplikasi, kembali ke terminal dan tekan:

```text
Ctrl + C
```

Untuk menjalankan aplikasi kembali, gunakan:

```bash
python -m streamlit run app.py
```

Tidak perlu menginstal ulang library setiap kali aplikasi dijalankan.

## 10. Daftar Fitur

Aplikasi menyediakan 15 fitur pengolahan citra:

| No. | Fitur | Fungsi |
|---|---|---|
| 1 | Grayscale | Mengubah citra berwarna menjadi keabuan |
| 2 | Brightness | Mengatur tingkat kecerahan citra |
| 3 | Contrast | Mengatur tingkat kontras citra |
| 4 | Negative | Membalik nilai intensitas piksel |
| 5 | Thresholding | Mengubah citra menjadi biner berdasarkan ambang batas |
| 6 | Thresholding Double | Memisahkan intensitas berdasarkan dua ambang batas |
| 7 | Noise | Menambahkan Gaussian Noise atau Salt & Pepper |
| 8 | Smoothing | Mengurangi noise menggunakan Mean, Gaussian, atau Median Filter |
| 9 | Sharpening | Mempertajam detail citra |
| 10 | Edge Detection | Mendeteksi tepi menggunakan Sobel, Prewitt, Roberts, Laplacian, dan Canny |
| 11 | Emboss | Memberikan efek timbul pada citra |
| 12 | Convolution | Melakukan operasi konvolusi menggunakan kernel |
| 13 | Equalization | Meningkatkan pemerataan distribusi intensitas histogram |
| 14 | Mirroring | Membalik citra secara horizontal atau vertikal |
| 15 | Rotation | Memutar citra berdasarkan sudut tertentu |

## 11. Teknologi yang Digunakan

- Python
- Streamlit
- OpenCV
- NumPy
- Matplotlib
- Streamlit-WebRTC & PyAV

## 12. Referensi Dokumentasi OpenCV

| Fitur / Topik | Fungsi / Modul OpenCV | Dokumentasi |
|---|---|---|
| Gambaran Umum Image Processing | `imgproc` Module | [Lihat Dokumentasi](https://docs.opencv.org/3.4.20/d2/d96/tutorial_py_table_of_contents_imgproc.html) |
| Grayscale | `cvtColor` | [Lihat Dokumentasi](https://docs.opencv.org/3.2.0/de/d25/imgproc_color_conversions.html) |
| Brightness & Contrast | `convertScaleAbs` | [Lihat Dokumentasi](https://docs.opencv.org/3.0-last-rst/modules/core/doc/operations_on_arrays.html#void%20convertScaleAbs(InputArray%20src,%20OutputArray%20dst,%20double%20alpha,%20double%20beta)) |
| Negative | Operasi Bitwise (`bitwise_not`) | [Lihat Dokumentasi](https://docs.opencv.org/4.10.0/d2/d18/group__core__hal__interface__logical.html) |
| Thresholding | `threshold` | [Lihat Dokumentasi](https://docs.opencv.org/3.4.9/d7/d1b/group__imgproc__misc.html#ggaa9e58d2860d4afa658ef70a9b1115576a147222a96556ebc1d948b372bcd7ac59) |
| Thresholding Double | Operasi Array (`inRange` / Thresholding) | [Lihat Dokumentasi](https://docs.opencv.org/3.4.4/d2/de8/group__core__array.html#ga48af0ab51e36436c5d04340e036ce981) |
| Smoothing (Mean / Box) | `blur` | [Lihat Dokumentasi](https://docs.opencv.org/4.13.0/d4/d86/group__imgproc__filter.html#ga8c45db9afe636703801b0b2e440fce37) |
| Smoothing (Gaussian) | `GaussianBlur` | [Lihat Dokumentasi](https://docs.opencv.org/4.13.0/d4/d86/group__imgproc__filter.html#gae8bdcd9154ed5ca3cbc1766d960f45c1) |
| Smoothing (Median) | `medianBlur` | [Lihat Dokumentasi](https://docs.opencv.org/4.13.0/d4/d86/group__imgproc__filter.html#ga564869aa33e58769b4469101aac458f9) |
| Sharpening, Emboss, Convolution & Prewitt/Roberts | `filter2D` | [Lihat Dokumentasi](https://docs.opencv.org/4.11.0/d4/dbd/tutorial_filter_2d.html) |
| Edge Detection (Sobel) | `Sobel` | [Lihat Dokumentasi](https://docs.opencv.org/5.0/main_modules/namespace_cv.html#group__imgproc__filter_1gacea54f142e81b6758cb6f375ce782c8d) |
| Edge Detection (Laplacian) | `Laplacian` | [Lihat Dokumentasi](https://docs.opencv.org/3.4.17/d5/db5/tutorial_laplace_operator.html) |
| Equalization | `equalizeHist` | [Lihat Dokumentasi](https://docs.opencv.org/4.13.0/d4/d1b/tutorial_histogram_equalization.html) |

## Catatan & Sumber Referensi

- Setiap fitur memiliki file Python tersendiri di dalam folder `fitur/`.
- Setiap fitur menggunakan satu fungsi utama bernama `run(image)`.
- Spesifikasi perancangan aplikasi tersedia di [docs/PRD_Aplikasi_Pengolahan_Citra.md](docs/PRD_Aplikasi_Pengolahan_Citra.md).
- File `__pycache__` dan bytecode Python tidak perlu dimasukkan ke repository Git (diatur melalui `.gitignore`).
- Sumber pustaka citra uji (digunakan untuk keperluan pembelajaran dan demonstrasi pengolahan citra):
  - [USC-SIPI Image Database](https://sipi.usc.edu/database/)
  - [TestImages](https://testimages.org/)
  - [Koleksi Citra Uji – Rinaldi Munir (STEI ITB)](https://informatika.stei.itb.ac.id/~rinaldi.munir/Koleksi/Citra%20Uji/CitraUji.htm)
  - [Waterloo Image Repository](https://links.uwaterloo.ca/Repository.html)
