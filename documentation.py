"""Halaman Dokumentasi Rumus & Teori Pengolahan Citra.

Setiap kategori di sidebar dipetakan langsung ke fitur di FEATURES:
Grayscale, Brightness, Contrast, Negative, Thresholding,
Thresholding Double, Noise, Smoothing, Sharpening, Edge Detection,
Emboss, Convolution, Equalization, Mirroring, Rotation.
"""

from __future__ import annotations

from datetime import datetime

import streamlit as st


# ============================================================
# KONFIGURASI & DATA
# ============================================================

# Sidebar: setiap entri = satu fitur di FEATURES
KATEGORI = [
    "Grayscale",
    "Brightness",
    "Contrast",
    "Negative",
    "Thresholding",
    "Thresholding Double",
    "Noise",
    "Smoothing",
    "Sharpening",
    "Edge Detection",
    "Emboss",
    "Convolution",
    "Equalization",
    "Mirroring",
    "Rotation",
]

# ============================================================
# 1. GRAYSCALE
# ============================================================

def doc_grayscale() -> None:
    st.markdown("## Grayscale")
    st.markdown(
        "Konversi citra berwarna (RGB) menjadi citra keabuan dilakukan dengan "
        "kombinasi linear kanal warna yang mempertimbangkan sensitivitas mata "
        "manusia. Mata lebih sensitif terhadap hijau, lalu merah, lalu biru."
    )

    st.markdown("### Rumus Luminance (ITU-R BT.601)")
    st.latex(r"Y = 0.299 \cdot R + 0.587 \cdot G + 0.114 \cdot B")
    st.markdown(
        "**Keterangan:** `Y` adalah nilai intensitas keabuan (0–255). "
        "Bobot 0.299 / 0.587 / 0.114 mengikuti persepsi mata manusia."
    )
    st.code(
        "gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)",
        language="python",
    )
    
    st.info(
        "`cv2.cvtColor` bekerja dengan cara mengonversi citra dari satu ruang "
        "warna ke ruang warna lain. Pada konversi `COLOR_RGB2GRAY`, setiap piksel "
        "berwarna (R, G, B) dihitung menjadi satu nilai keabuan menggunakan "
        "kombinasi linear yang mempertimbangkan sensitivitas mata manusia: "
        "Y = 0.299·R + 0.587·G + 0.114·B. Bobot hijau paling besar karena mata "
        "manusia paling sensitif terhadap warna hijau, sedangkan biru paling "
        "kecil. Hasilnya adalah citra single-channel 8-bit dengan rentang 0–255, "
        "di mana 0 adalah hitam dan 255 adalah putih."
    )

# ============================================================
# 2. BRIGHTNESS
# ============================================================

def doc_brightness() -> None:
    st.markdown("## Brightness")
    st.markdown(
        "Brightness menggeser nilai intensitas setiap piksel sebesar nilai "
        "konstan. Transformasi ini bersifat **aditif**."
    )

    st.markdown("### Rumus")
    st.latex(r"g(x,y) = f(x,y) + \beta")
    st.markdown(
        "- `f(x,y)` citra asli\n"
        "- `β` nilai pergeseran (positif → lebih terang, negatif → lebih gelap)\n"
        "- `g(x,y)` citra hasil"
    )
    st.markdown(
        "Karena nilai piksel 8-bit dibatasi 0–255, operasi ini memerlukan "
        "**clipping**:"
    )
    st.latex(
        r"g(x,y) = \min\left(255, \max\left(0, f(x,y) + \beta\right)\right)"
    )
    st.code(
        "return cv2.convertScaleAbs(image, alpha=1, beta=beta)",
        language="python",
    )
    st.info(
        "`cv2.convertScaleAbs` melakukan `|α·f + β|` lalu clipping ke 0–255, "
        "sehingga aman dari overflow."
    )


# ============================================================
# 3. CONTRAST
# ============================================================

def doc_contrast() -> None:
    st.markdown("## Contrast")
    st.markdown(
        "Contrast meregangkan atau memampatkan rentang intensitas. "
        "Transformasi ini bersifat **multiplikatif**."
    )

    st.markdown("### Rumus")
    st.latex(r"g(x,y) = \alpha \cdot f(x,y)")
    st.markdown(
        "- `α > 1` → contrast meningkat (rentang melebar)\n"
        "- `0 < α < 1` → contrast menurun (rentang menyempit)\n"
        "- `α = 1` → tidak berubah\n"
        "- `α = 0` → citra hitam total"
    )

    st.code(
        "return cv2.convertScaleAbs(image, alpha=alpha, beta=0)",
        language="python",
    )
    
    st.info(
            "`cv2.convertScaleAbs` melakukan `|α·f + β|` lalu clipping ke 0–255, "
            "sehingga aman dari overflow."
        )

# ============================================================
# 4. NEGATIVE
# ============================================================

def doc_negative() -> None:
    st.markdown("## Negative")
    st.markdown(
        "Membalik intensitas piksel: area terang menjadi gelap dan sebaliknya. "
        "Berguna untuk menonjolkan detail pada area gelap, misalnya pada "
        "citra medis (X-ray)."
    )

    st.markdown("### Rumus")
    st.latex(r"g(x,y) = 255 - f(x,y)")
    st.code("return cv2.bitwise_not(image)", language="python")
    st.info(
                "`cv2.bitwise_not` melakukan konversi nilai pixel dari desimal menjadi biner kemudian " 
                "melakukan pembalikan bit (inversi) dimana setiap angka 0 menjadi 1 dan angka 1 menjadi 0,"
                "Dalam sistem 8-bit, operasi ini sama dengan menghitung 255 - nilai_piksel. "
            )

# ============================================================
# 5. THRESHOLDING
# ============================================================

def doc_thresholding() -> None:
    st.markdown("## Thresholding")
    st.markdown(
        "Mengubah citra keabuan menjadi biner berdasarkan ambang `T`. "
        "Piksel di atas T menjadi putih, di bawah T menjadi hitam."
    )

    st.markdown("### Rumus Thresholding")
    st.latex(
        r"g(x,y) = \begin{cases}"
        r"255 & \text{jika } f(x,y) > T \\"
        r"0 & \text{jika } f(x,y) \leq T"
        r"\end{cases}"
    )
    st.code(
        "_, thresh = cv2.threshold(gray, T, 255, cv2.THRESH_BINARY)",
        language="python",
    )
    
    st.info(
                "`cv2.threshold` bekerja dengan cara membandingkan nilai piksel dengan nilai ambang, "
                "sedangkan `cv2.THRESH_BINARY` adalah parameter atau aturan dari fungsi `cv2.threshold` "
                "yang mengubah nilai di atas ambang menjadi putih (255) dan di bawah ambang menjadi hitam (0)."
            )

# ============================================================
# 6. THRESHOLDING DOUBLE
# ============================================================

def doc_thresholding_double() -> None:
    st.markdown("## Thresholding Double")
    st.markdown(
        "Membagi citra menjadi **tiga kelas intensitas** (rendah, sedang, "
        "tinggi) menggunakan dua nilai ambang `T₁` dan `T₂`. Berguna untuk "
        "segmentasi multi-level, misalnya memisahkan latar, objek, dan "
        "highlight."
    )

    st.markdown("### Rumus")
    st.latex(
    r"g(x,y) = \begin{cases}"
    r"255 & \text{jika } T_1 \leq f(x,y) \leq T_2 \\[4pt]"
    r"0   & \text{jika } f(x,y) < T_1 \text{ atau } f(x,y) > T_2"
    r"\end{cases}"
    )
    
    st.code(
        "T1 = st.sidebar.slider(T1 (batas bawah), 0, 254, 50)\n"
        "T2 = st.sidebar.slider(T2 (batas atas), T1+1, 255, 200)\n"
        "mask = cv2.inRange(gray, T1, T2)",
        language="python",
    )
    
    st.info(
                "`cv2.inRange` bekerja dengan cara membandingkan nilai piksel dengan nilai ambang 1 dan nilai ambang 2, "
                "jika nilai piksel berada di antara ambang 1 dan ambang 2, nilai piksel menjadi putih (255), "
                "sedangkan jika berada di luar ambang 1 dan ambang 2, nilai piksel menjadi hitam (0)."
            )

# ============================================================
# 7. NOISE
# ============================================================

def doc_noise() -> None:
    st.markdown("## Noise")
    st.markdown(
        "Fitur Noise menambahkan gangguan acak ke citra untuk keperluan "
        "demonstrasi. Aplikasi ini mendukung dua jenis noise: "
        "**Gaussian** dan **Salt & Pepper**."
    )

    tabs = st.tabs(["Gaussian Noise", "Salt & Pepper"])

    # --------------------------------------------------------
    with tabs[0]:
        st.markdown("### Gaussian Noise")
        st.markdown(
            "Noise Gaussian mengikuti distribusi normal dengan rata-rata 0 "
            "dan standar deviasi `σ` yang dikontrol oleh slider intensitas."
        )

        st.markdown("### Rumus")
        st.latex(
            r"g(x,y) = \text{saturate}\left(f(x,y) + n(x,y)\right)"
        )
        st.latex(
            r"n(x,y) \sim \mathcal{N}(0, \sigma^2), \quad "
            r"\sigma = 255 \cdot \text{intensitas}"
        )
        st.latex(
            r"\text{saturate}(z) = \min\left(255, \max\left(0, z\right)\right)"
        )
        st.markdown(
            "- `f(x,y)` = citra asli\n"
            "- `n(x,y)` = noise acak Gaussian\n"
            "- `σ` = standar deviasi noise (0–255)\n"
            "- `intensitas` = slider 0.0–1.0"
        )

        st.divider()
        st.markdown("### Implementasi")
        st.code(
            "noise = np.zeros(image.shape, np.int16)\n"
            "cv2.randn(noise, 0, 255 * intensitas)\n"
            "noise = noise.astype(np.uint8)\n"
            "return cv2.add(image, noise)",
            language="python",
        )

        st.markdown("**Penjelasan tiap baris:**")
        st.markdown(
            "1. `np.zeros(...)` membuat array noise kosong bertipe `int16` "
            "(agar bisa menampung nilai negatif)\n"
            "2. `cv2.randn(noise, 0, 255*intensitas)` mengisi dengan nilai "
            "acak Gaussian: mean = 0, stddev = 255·intensitas\n"
            "3. `.astype(np.uint8)` mengonversi ke 8-bit — **perhatikan:** "
            "nilai negatif akan wrap-around, bukan di-clip\n"
            "4. `cv2.add(...)` menjumlahkan dengan **saturasi** (clipping 0–255)"
        )

    # --------------------------------------------------------
    with tabs[1]:
        st.markdown("### Salt & Pepper Noise")
        st.markdown(
            "Noise Salt & Pepper mengganti sebagian piksel menjadi **putih "
            "(salt = 255)** atau **hitam (pepper = 0)** secara acak. "
            "Berbeda dari Gaussian, noise ini bersifat **impulsif** — "
            "nilainya ekstrem, bukan bertahap."
        )

        st.markdown("### Rumus")
        st.latex(
            r"g(x,y) = \begin{cases}"
            r"255 & \text{dengan probabilitas } p/2 \\[4pt]"
            r"0   & \text{dengan probabilitas } p/2 \\[4pt]"
            r"f(x,y) & \text{dengan probabilitas } 1 - p"
            r"\end{cases}"
        )
        st.markdown(
            "- `p` = nilai slider intensitas (0.0–1.0)\n"
            "- `p/2` = proporsi piksel yang menjadi salt\n"
            "- `p/2` = proporsi piksel yang menjadi pepper\n"
            "- Total piksel yang diubah ≈ `p · H · W`"
        )

        st.divider()
        st.markdown("### Implementasi")
        st.code(
            "out = image.copy()\n"
            "h, w = image.shape[:2]\n"
            "num_salt = int(h * w * intensitas / 2)\n"
            "num_pepper = num_salt\n"
            "\n"
            "# Salt (putih)\n"
            "coords = [np.random.randint(0, i-1, num_salt) for i in (h, w)]\n"
            "out[coords[0], coords[1]] = 255\n"
            "\n"
            "# Pepper (hitam)\n"
            "coords = [np.random.randint(0, i-1, num_pepper) for i in (h, w)]\n"
            "out[coords[0], coords[1]] = 0\n"
            "return out",
            language="python",
        )

        st.markdown("**Penjelasan:**")
        st.markdown(
            "1. `num_salt = int(h·w·intensitas/2)` = jumlah piksel salt "
            "(setengah dari total piksel yang akan diubah)\n"
            "2. `np.random.randint(0, i-1, num_salt)` menghasilkan koordinat "
            "acak untuk baris dan kolom\n"
            "3. `out[coords[0], coords[1]] = 255` mengubah piksel tersebut "
            "menjadi putih\n"
            "4. Langkah yang sama diulang untuk pepper dengan nilai 0"
        )

# ============================================================
# 8. SMOOTHING
# ============================================================

def doc_smoothing() -> None:
    st.markdown("## Smoothing")
    st.markdown(
        "Smoothing (penghalusan) adalah operasi untuk mengurangi noise dan "
        "detail frekuensi tinggi pada citra. Aplikasi ini menyediakan tiga "
        "metode: **Mean**, **Gaussian**, dan **Median**, dengan pilihan "
        "kernel `3×3`, `5×5`, atau `7×7`."
        "Semua kernel yang tersedia berukuran **ganjil** (3, 5, 7). Ini "
        "disyaratkan OpenCV untuk `GaussianBlur` dan `medianBlur`, dan "
        "memastikan ada piksel pusat pada kernel."
    )

    tabs = st.tabs(["Mean", "Gaussian", "Median"])

    # ========================================================
    # MEAN
    # ========================================================
    with tabs[0]:
        st.markdown("### Mean / Average Blur")
        st.markdown(
            "Mean blur mengganti setiap piksel dengan **rata-rata** nilai "
            "piksel di dalam jendela kernel. Semua piksel diberi bobot sama, "
            "sehingga hasilnya paling halus tetapi paling mengaburkan tepi."
        )

        st.markdown("### Rumus")
        st.latex(
            r"g(x,y) = \frac{1}{k^2} \sum_{i=0}^{k-1} \sum_{j=0}^{k-1} "
            r"f(x+i, y+j)"
        )
        st.markdown(
            "- `k` = ukuran kernel (3, 5, atau 7)\n"
            "- `k²` = jumlah piksel dalam kernel (9, 25, atau 49)\n"
            "- Faktor `1/k²` adalah **normalisasi** agar kecerahan rata-rata "
            "citra tidak berubah"
        )

        st.code(
            "return cv2.blur(image, (k, k))",
            language="python",
        )
        
        st.info(
            "`cv2.blur` bekerja dengan cara mengambil rata-rata nilai piksel di dalam "
            "area kernel, lalu mengganti nilai piksel pusat dengan rata-rata tersebut. "
            "Semua piksel di dalam kernel diberi bobot yang sama, sehingga hasilnya "
            "merata dan halus, tetapi tepi objek ikut terkaburkan."
        )

    # ========================================================
    # GAUSSIAN
    # ========================================================
    with tabs[1]:
        st.markdown("### Gaussian Blur")
        st.markdown(
            "Gaussian blur memberi bobot lebih besar pada piksel yang dekat "
            "dengan pusat kernel, mengikuti distribusi Gaussian 2D. "
            "Hasilnya lebih halus dan tepi sedikit lebih terjaga "
            "dibanding mean blur."
        )

        st.markdown("### Rumus")
        st.latex(
            r"G_0(x,y) = A \cdot "
            r"e^{ -\left( \dfrac{(x-\mu_x)^2}{2\sigma_x^2} + "
            r"\dfrac{(y-\mu_y)^2}{2\sigma_y^2} \right) }"
        )
        st.markdown(
            "- `μx, μy` = pusat kernel (biasanya `(k-1)/2`)\n"
            "- `σx, σy` = standar deviasi (mengontrol tingkat blur)\n"
            "- `A` = konstanta normalisasi agar total bobot = 1"
        )
        
        st.code(
            "return cv2.GaussianBlur(image, (k, k), 0)",
            language="python",
        )
        
        st.info(
            "`cv2.GaussianBlur` bekerja dengan cara memberi bobot berbeda pada setiap "
            "piksel di dalam kernel, di mana piksel yang lebih dekat ke pusat mendapat "
            "bobot lebih besar dan piksel yang lebih jauh mendapat bobot lebih kecil, "
            "mengikuti distribusi Gaussian. Bobot ini kemudian dikalikan dengan nilai "
            "piksel dan dijumlahkan, sehingga hasilnya lebih halus dan tepi objek "
            "sedikit lebih terjaga dibanding mean blur."
        )
    # ========================================================
    # MEDIAN
    # ========================================================
    with tabs[2]:
        st.markdown("### Median Blur")
        st.markdown(
            "Median blur **tidak** menggunakan konvolusi. Setiap piksel "
            "diganti dengan nilai **median** (nilai tengah setelah diurutkan) "
            "dari piksel-piksel di dalam jendela kernel. "
            "Sangat efektif menghilangkan noise impulsif."
        )

        st.markdown("### Rumus")
        st.latex(
            r"g(x,y) = \text{median}\left\{ "
            r"f(i,j) \;\middle|\; (i,j) \in W_{k \times k}(x,y) "
            r"\right\}"
        )
        st.markdown(
            "- `W_{k×k}(x,y)` = jendela kernel berukuran `k×k` di sekitar `(x,y)`\n"
            "- `median` = nilai tengah dari `k²` nilai yang telah diurutkan\n"
            "- Untuk kernel 3×3: median adalah nilai ke-5 dari 9 nilai\n"
            "- Untuk kernel 5×5: median adalah nilai ke-13 dari 25 nilai"
        )

        st.code(
            "return cv2.medianBlur(image, k)",
            language="python",
        )
        st.info(
            "`cv2.medianBlur` bekerja dengan cara mengurutkan semua nilai piksel di "
            "dalam area kernel, lalu mengganti nilai piksel pusat dengan nilai tengah "
            "(median) dari urutan tersebut. Karena nilai noise ekstrem seperti 0 atau "
            "255 akan berada di urutan paling awal atau paling akhir, nilai tersebut "
            "tidak akan terpilih sebagai median, sehingga noise salt & pepper dapat "
            "dihilangkan tanpa mengaburkan tepi objek."
        )

# ============================================================
# 9. SHARPENING
# ============================================================

def doc_sharpening() -> None:
    st.markdown("## Sharpening")
    st.markdown(
        "Menonjolkan tepi dan detail halus pada citra dengan memperkuat "
        "perbedaan intensitas antar piksel yang berdekatan. Kebalikan dari "
        "smoothing, sharpening membuat citra terlihat lebih tajam dan jelas."
    )

    st.markdown("### Rumus")
    st.latex(
        r"g(x,y) = \sum_{i=-1}^{1} \sum_{j=-1}^{1} "
        r"K(i,j) \cdot f(x+i, y+j)"
    )
    st.latex(
        r"K = \begin{bmatrix}"
        r"0 & -1 & 0 \\ -1 & 5 & -1 \\ 0 & -1 & 0"
        r"\end{bmatrix}"
    )
    st.code(
        "kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])\n"
        "return cv2.filter2D(image, -1, kernel)",
        language="python",
    )
    st.info(
        "`cv2.filter2D` bekerja dengan cara menggeser kernel 3×3 ke seluruh "
        "piksel citra, mengalikan setiap elemen kernel dengan piksel di "
        "bawahnya, lalu menjumlahkan semua hasilnya. Kernel sharpening "
        "memiliki nilai pusat 5 dan tetangga -1, sehingga piksel pusat "
        "diperkuat sementara tetangganya dilemahkan — perbedaan intensitas "
        "di sekitar tepi menjadi lebih tajam. Jumlah seluruh elemen kernel "
        "adalah 1 (0-1+0-1+5-1+0-1+0 = 1), sehingga kecerahan rata-rata "
        "citra tetap terjaga."
    )

# ============================================================
# 10. EDGE DETECTION
# ============================================================

def doc_edge_detection() -> None:
    st.markdown("## Edge Detection")
    st.markdown(
        "Mendeteksi tepi objek dengan mencari perubahan intensitas piksel yang "
        "tajam. Tepi muncul di batas objek, bayangan, atau tekstur. Tersedia "
        "lima metode: Sobel, Prewitt, Roberts, Laplacian, dan Canny."
    )

    tabs = st.tabs(["Sobel", "Prewitt", "Roberts", "Laplacian", "Canny"])

    # ========================================================
    # SOBEL
    # ========================================================
    with tabs[0]:
        st.markdown("### Sobel")
        st.markdown(
            "Menghitung gradien citra dengan kernel 3×3 yang memberi bobot "
            "lebih besar pada piksel pusat, sehingga lebih tahan terhadap noise "
            "dibanding Prewitt."
        )

        st.markdown("### Rumus")
        st.latex(
            r"G_x = \begin{bmatrix} -1 & 0 & +1 \\ -2 & 0 & +2 \\ -1 & 0 & +1 \end{bmatrix} * I"
        )
        st.latex(
            r"G_y = \begin{bmatrix} -1 & -2 & -1 \\ 0 & 0 & 0 \\ +1 & +2 & +1 \end{bmatrix} * I"
        )
        st.latex(r"G = \sqrt{G_x^2 + G_y^2} \approx |G_x| + |G_y|")
        st.code(
            "gx = cv2.Sobel(gray, cv2.CV_16S, 1, 0, ksize=3)\n"
            "gy = cv2.Sobel(gray, cv2.CV_16S, 0, 1, ksize=3)\n"
            "gx = cv2.convertScaleAbs(gx)\n"
            "gy = cv2.convertScaleAbs(gy)\n"
            "edge = cv2.addWeighted(gx, 0.5, gy, 0.5, 0)",
            language="python",
        )
        st.info(
            "`cv2.Sobel` bekerja dengan cara mengkonvolusi citra menggunakan "
            "dua kernel terpisah: kernel horizontal (`Gx`) mendeteksi perubahan "
            "intensitas ke arah x (tepi vertikal), dan kernel vertikal (`Gy`) "
            "mendeteksi perubahan ke arah y (tepi horizontal). `cv2.CV_16S` "
            "digunakan agar nilai negatif dari hasil konvolusi tidak hilang "
            "karena overflow. `cv2.convertScaleAbs` mengubah nilai kembali ke "
            "8-bit dengan mengambil nilai absolut. Terakhir, `cv2.addWeighted` "
            "menggabungkan kedua gradien dengan bobot 50:50. Kernel Sobel "
            "menggabungkan smoothing Gaussian ringan, sehingga lebih stabil "
            "terhadap noise dibanding kernel diferensiasi sederhana[citation:1][citation:6]."
        )

    # ========================================================
    # PREWITT
    # ========================================================
    with tabs[1]:
        st.markdown("### Prewitt")
        st.markdown(
            "Mirip Sobel, tetapi semua bobot dalam kernel bernilai sama. "
            "Tidak ada penekanan pada piksel pusat, sehingga lebih sederhana "
            "tetapi lebih sensitif terhadap noise."
        )

        st.markdown("### Rumus")
        st.latex(
            r"G_x = \begin{bmatrix} -1 & 0 & +1 \\ -1 & 0 & +1 \\ -1 & 0 & +1 \end{bmatrix} * I"
        )
        st.latex(
            r"G_y = \begin{bmatrix} -1 & -1 & -1 \\ 0 & 0 & 0 \\ +1 & +1 & +1 \end{bmatrix} * I"
        )
        st.latex(r"G = \sqrt{G_x^2 + G_y^2}")
        st.code(
            "kx = np.array([[-1,0,1],[-1,0,1],[-1,0,1]], dtype=np.float32)\n"
            "ky = np.array([[-1,-1,-1],[0,0,0],[1,1,1]], dtype=np.float32)\n"
            "gx = cv2.filter2D(gray, cv2.CV_16S, kx)\n"
            "gy = cv2.filter2D(gray, cv2.CV_16S, ky)\n"
            "gx = cv2.convertScaleAbs(gx)\n"
            "gy = cv2.convertScaleAbs(gy)\n"
            "edge = cv2.addWeighted(gx, 0.5, gy, 0.5, 0)",
            language="python",
        )
        st.info(
            "`cv2.filter2D` melakukan operasi konvolusi manual dengan kernel "
            "yang ditentukan sendiri. Berbeda dari Sobel yang memberi bobot 2 "
            "pada piksel tengah kernel, Prewitt menggunakan bobot seragam 1 "
            "untuk semua piksel. Akibatnya, Prewitt cenderung mendeteksi tepi "
            "lebih tebal dan lebih mudah terganggu noise. Karena OpenCV tidak "
            "menyediakan fungsi `Prewitt` bawaan, implementasinya dilakukan "
            "manual menggunakan `cv2.filter2D` dengan kernel yang didefinisikan "
            "sebagai array NumPy."
        )

    # ========================================================
    # ROBERTS
    # ========================================================
    with tabs[2]:
        st.markdown("### Roberts Cross")
        st.markdown(
            "Menggunakan kernel 2×2 diagonal. Sangat ringan dan cepat, tetapi "
            "paling sensitif terhadap noise dan kurang akurat untuk tepi miring."
        )

        st.markdown("### Rumus")
        st.latex(
            r"G_x = \begin{bmatrix} +1 & 0 \\ 0 & -1 \end{bmatrix} * I"
        )
        st.latex(
            r"G_y = \begin{bmatrix} 0 & +1 \\ -1 & 0 \end{bmatrix} * I"
        )
        st.latex(r"G = \sqrt{G_x^2 + G_y^2}")
        st.code(
            "kx = np.array([[1,0],[0,-1]], dtype=np.float32)\n"
            "ky = np.array([[0,1],[-1,0]], dtype=np.float32)\n"
            "gx = cv2.filter2D(gray, cv2.CV_16S, kx)\n"
            "gy = cv2.filter2D(gray, cv2.CV_16S, ky)\n"
            "gx = cv2.convertScaleAbs(gx)\n"
            "gy = cv2.convertScaleAbs(gy)\n"
            "edge = cv2.addWeighted(gx, 0.5, gy, 0.5, 0)",
            language="python",
        )
        st.info(
            "Roberts Cross adalah salah satu operator deteksi tepi paling awal, "
            "diperkenalkan oleh Lawrence Roberts pada 1963. Ia mengaproksimasi "
            "gradien dengan menghitung selisih antara piksel yang berdekatan "
            "secara diagonal[citation:3]. Karena kernelnya hanya 2×2, Roberts "
            "sangat cepat tetapi tidak memiliki mekanisme smoothing sama sekali, "
            "sehingga sangat rentan terhadap noise. OpenCV tidak menyediakan "
            "fungsi Roberts bawaan; implementasinya menggunakan `cv2.filter2D` "
            "dengan kernel 2×2 yang didefinisikan manual."
        )

    # ========================================================
    # LAPLACIAN
    # ========================================================
    with tabs[3]:
        st.markdown("### Laplacian")
        st.markdown(
            "Menggunakan turunan kedua dari intensitas citra. Menonjolkan "
            "perubahan mendadak dan area dengan kontras tinggi, tetapi sangat "
            "sensitif terhadap noise."
        )

        st.markdown("### Rumus")
        st.latex(
            r"\nabla^2 f = \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2}"
        )
        st.latex(
            r"K = \begin{bmatrix} 0 & 1 & 0 \\ 1 & -4 & 1 \\ 0 & 1 & 0 \end{bmatrix}"
        )
        st.code(
            "lap = cv2.Laplacian(gray, cv2.CV_16S, ksize=3)\n"
            "edge = cv2.convertScaleAbs(lap)",
            language="python",
        )
        st.info(
            "`cv2.Laplacian` menghitung turunan kedua citra. Jika Sobel "
            "mendeteksi tepi dari turunan pertama (gradien), Laplacian "
            "mendeteksinya dari turunan kedua: pada tepi yang tajam, turunan "
            "kedua melewati nol (zero-crossing)[citation:7][citation:10]. "
            "Kernel yang digunakan memiliki jumlah = 0, sehingga area citra "
            "yang seragam (tanpa perubahan) akan menghasilkan nilai 0. "
            "`cv2.CV_16S` diperlukan karena hasil turunan kedua bisa negatif. "
            "Karena sangat sensitif noise, Laplacian biasanya diterapkan "
            "setelah Gaussian blur (menjadi Laplacian of Gaussian / LoG)."
        )

    # ========================================================
    # CANNY
    # ========================================================
    with tabs[4]:
        st.markdown("### Canny")
        st.markdown(
            "Algoritma deteksi tepi multi-tahap yang dianggap paling optimal. "
            "Menghasilkan tepi tipis dan bersih dengan dua threshold untuk "
            "hysteresis."
        )

        st.markdown("### Rumus")
        st.markdown("**1. Gradien (Sobel):**")
        st.latex(
            r"G = \sqrt{G_x^2 + G_y^2}, \quad \theta = \arctan\left(\frac{G_y}{G_x}\right)"
        )
        st.markdown("**2. Hysteresis (dua threshold):**")
        st.latex(
            r"\text{edge} = \begin{cases}"
            r"\text{kuat} & \text{jika } G > T_2 \\[4pt]"
            r"\text{lemah (pertahankan jika terhubung ke kuat)} & \text{jika } T_1 < G \leq T_2 \\[4pt]"
            r"\text{ditolak} & \text{jika } G \leq T_1"
            r"\end{cases}"
        )
        st.code(
            "t1 = st.sidebar.slider(\"Threshold 1\", 0, 255, 50)\n"
            "t2 = st.sidebar.slider(\"Threshold 2\", 0, 255, 150)\n"
            "edge = cv2.Canny(gray, t1, t2)",
            language="python",
        )
        st.info(
            "`cv2.Canny` bekerja dalam lima tahap: (1) Gaussian blur untuk "
            "mengurangi noise, (2) menghitung gradien dengan Sobel, (3) "
            "non-maximum suppression untuk menipiskan tepi menjadi satu piksel, "
            "(4) double threshold untuk memisahkan tepi kuat dan lemah, dan "
            "(5) hysteresis untuk mempertahankan tepi lemah yang terhubung ke "
            "tepi kuat[citation:5][citation:11]. Threshold 1 adalah batas bawah, "
            "Threshold 2 adalah batas atas. OpenCV merekomendasikan rasio "
            "Threshold 2 : Threshold 1 antara 2:1 hingga 3:1. Semakin kecil "
            "kedua nilai, semakin banyak tepi yang terdeteksi (termasuk noise)."
        )


# ============================================================
# 11. EMBOSS
# ============================================================

def doc_emboss() -> None:
    st.markdown("## Emboss")
    st.markdown(
        "Memberikan efek timbul (3D) pada citra dengan menonjolkan tepi pada "
        "satu arah tertentu dan meredam area datar. Hasilnya terlihat seperti "
        "relief pada logam atau ukiran."
    )

    st.markdown("### Rumus")
    st.latex(
        r"g(x,y) = \sum_{i=-1}^{1} \sum_{j=-1}^{1} "
        r"K(i,j) \cdot f(x+i, y+j) + 128"
    )
    st.latex(
        r"K = \begin{bmatrix}"
        r"-2 & -1 & 0 \\ -1 & 1 & 1 \\ 0 & 1 & 2"
        r"\end{bmatrix}"
    )
    st.code(
        "kernel = np.array([[-2,-1,0],[-1,1,1],[0,1,2]], dtype=np.float32)\n"
        "emboss = cv2.filter2D(image, -1, kernel)\n"
        "return cv2.add(emboss, 128)",
        language="python",
    )
    st.info(
        "`cv2.filter2D` bekerja dengan cara menggeser kernel 3×3 ke seluruh "
        "piksel citra, mengalikan setiap elemen kernel dengan piksel di "
        "bawahnya, lalu menjumlahkan semua hasilnya. Kernel emboss memiliki "
        "pola diagonal dengan bobot negatif di kiri-atas dan bobot positif di "
        "kanan-bawah, sehingga piksel yang lebih terang dari tetangganya di "
        "arah tertentu akan diperkuat, sementara area datar saling meniadakan. "
        "Jumlah seluruh elemen kernel adalah 1 (-2-1+0-1+1+1+0+1+2 = 1), "
        "sehingga area datar akan menghasilkan nilai mendekati 0. Karena nilai "
        "0 pada citra 8-bit berarti hitam, ditambahkan offset 128 melalui "
        "`cv2.add` agar area datar menjadi abu-abu netral — inilah yang "
        "menciptakan ilusi relief 3D."
    )

# ============================================================
# 12. CONVOLUTION
# ============================================================

def doc_convolution() -> None:
    st.markdown("## Convolution")
    st.markdown(
        "Operasi inti di balik hampir semua filter citra. Sebuah kernel kecil "
        "digeser ke seluruh citra, dan setiap piksel output adalah kombinasi "
        "linear dari piksel-piksel di sekitarnya. Aplikasi ini menyediakan "
        "empat preset kernel: **Identity**, **Box Blur**, **Sharpen**, dan "
        "**Edge**."
    )

    st.markdown("### Rumus")
    st.latex(
        r"g(x,y) = \sum_{i=-1}^{1} \sum_{j=-1}^{1} "
        r"K(i,j) \cdot f(x+i, y+j)"
    )
    st.markdown(
        "- `f(x,y)` = citra input\n"
        "- `K(i,j)` = kernel 3×3\n"
        "- `g(x,y)` = citra output"
    )

    st.divider()

    tabs = st.tabs(["Identity", "Box Blur", "Sharpen", "Edge"])

    # ========================================================
    # IDENTITY
    # ========================================================
    with tabs[0]:
        st.markdown("### Identity")
        st.markdown(
            "Kernel identitas tidak mengubah citra sama sekali. Setiap piksel "
            "output sama persis dengan piksel input. Berguna sebagai titik "
            "referensi untuk memahami cara kerja konvolusi."
        )
        st.latex(
            r"K = \begin{bmatrix}"
            r"0 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0"
            r"\end{bmatrix}"
        )
        st.code(
            "kernel = np.array([[0,0,0],[0,1,0],[0,0,0]], dtype=np.float32)\n"
            "return cv2.filter2D(image, -1, kernel)",
            language="python",
        )
        st.info(
            "Kernel identity hanya memiliki satu nilai 1 di pusat dan 0 di "
            "sekitarnya. Saat `cv2.filter2D` menggeser kernel ini ke seluruh "
            "citra, hanya piksel pusat yang dikalikan dengan 1, sedangkan "
            "piksel tetangga dikalikan dengan 0. Hasilnya, nilai piksel output "
            "sama persis dengan nilai piksel input. Kernel ini sering dipakai "
            "untuk memverifikasi bahwa implementasi konvolusi berjalan benar."
        )

    # ========================================================
    # BOX BLUR
    # ========================================================
    with tabs[1]:
        st.markdown("### Box Blur")
        st.markdown(
            "Menghaluskan citra dengan mengganti setiap piksel dengan "
            "rata-rata dari 9 piksel di sekitarnya. Setara dengan `cv2.blur` "
            "dengan kernel 3×3."
        )
        st.latex(
            r"K = \frac{1}{9} \begin{bmatrix}"
            r"1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1"
            r"\end{bmatrix}"
        )
        st.code(
            "kernel = np.ones((3,3), dtype=np.float32) / 9\n"
            "return cv2.filter2D(image, -1, kernel)",
            language="python",
        )
        st.info(
            "Kernel box blur memiliki semua elemen bernilai 1, lalu dibagi "
            "dengan 9 (jumlah elemen) agar total bobot = 1. Normalisasi ini "
            "penting: tanpa pembagian, hasil konvolusi akan 9× lebih terang. "
            "Saat `cv2.filter2D` menggeser kernel ke seluruh citra, setiap "
            "piksel output adalah rata-rata dari 9 piksel di sekitarnya. "
            "Efeknya, noise dan detail halus berkurang, tetapi tepi objek "
            "juga ikut terkaburkan secara merata."
        )

    # ========================================================
    # SHARPEN
    # ========================================================
    with tabs[2]:
        st.markdown("### Sharpen")
        st.markdown(
            "Menonjolkan tepi dan detail dengan memperkuat piksel pusat dan "
            "melemahkan tetangganya. Setara dengan fitur Sharpening."
        )
        st.latex(
            r"K = \begin{bmatrix}"
            r"0 & -1 & 0 \\ -1 & 5 & -1 \\ 0 & -1 & 0"
            r"\end{bmatrix}"
        )
        st.code(
            "kernel = np.array([[0,-1,0],[-1,5,-1],[0,-1,0]], dtype=np.float32)\n"
            "return cv2.filter2D(image, -1, kernel)",
            language="python",
        )
        st.info(
            "Kernel sharpen memiliki nilai pusat 5 dan tetangga -1. Saat "
            "konvolusi dilakukan, piksel pusat diperkuat 5×, sementara piksel "
            "di atas, bawah, kiri, dan kanan dikurangi. Jika piksel pusat lebih "
            "terang dari rata-rata tetangganya (area tepi), hasilnya akan "
            "semakin terang. Sebaliknya, jika lebih gelap, hasilnya semakin "
            "gelap. Inilah yang membuat tepi terlihat lebih tajam. Jumlah "
            "seluruh elemen kernel adalah 1 (0-1+0-1+5-1+0-1+0 = 1), sehingga "
            "kecerahan rata-rata citra tetap terjaga."
        )

    # ========================================================
    # EDGE
    # ========================================================
    with tabs[3]:
        st.markdown("### Edge")
        st.markdown(
            "Mendeteksi tepi dengan menonjolkan perbedaan intensitas antara "
            "piksel pusat dan semua tetangganya. Mirip dengan operator "
            "Laplacian."
        )
        st.latex(
            r"K = \begin{bmatrix}"
            r"-1 & -1 & -1 \\ -1 & 8 & -1 \\ -1 & -1 & -1"
            r"\end{bmatrix}"
        )
        st.code(
            "kernel = np.array([[-1,-1,-1],[-1,8,-1],[-1,-1,-1]], dtype=np.float32)\n"
            "return cv2.filter2D(image, -1, kernel)",
            language="python",
        )
        st.info(
            "Kernel edge memiliki nilai pusat 8 dan semua tetangga -1. Jumlah "
            "seluruh elemen kernel adalah 0 (-1×8 + 8 = 0), sehingga area citra "
            "yang seragam (tanpa perubahan) akan menghasilkan nilai 0 (hitam). "
            "Hanya di area tepi — di mana piksel pusat berbeda dari "
            "tetangganya — hasilnya akan bernilai positif atau negatif. Karena "
            "`cv2.filter2D` dengan `ddepth=-1` mengembalikan tipe data yang "
            "sama dengan input (uint8), nilai negatif akan di-clip menjadi 0. "
            "Untuk melihat tepi dengan lebih jelas, biasanya digunakan "
            "`cv2.convertScaleAbs` setelahnya agar nilai absolut diambil."
        )

    # ========================================================
    # CATATAN UMUM
    # ========================================================
    st.divider()
    st.markdown("### Catatan: Konvolusi vs Korelasi")
    st.markdown(
        "Secara matematis, **konvolusi** membalik kernel 180° sebelum "
        "dikalikan dengan citra, sedangkan **korelasi** tidak. "
        "`cv2.filter2D` sebenarnya melakukan **korelasi**, bukan konvolusi "
        "murni. Namun untuk kernel yang **simetris** (seperti keempat preset "
        "di atas), hasilnya identik, sehingga perbedaan ini tidak berdampak "
        "praktis."
    )
    st.latex(
        r"\text{Konvolusi: } g(x,y) = \sum_{i,j} K(i,j) \cdot f(x-i, y-j)"
    )
    st.latex(
        r"\text{Korelasi: } g(x,y) = \sum_{i,j} K(i,j) \cdot f(x+i, y+j)"
    )


# ============================================================
# 13. EQUALIZATION
# ============================================================

def doc_equalization() -> None:
    st.markdown("## Equalization")
    st.markdown(
        "Histogram equalization meratakan distribusi intensitas piksel agar "
        "kontras citra meningkat. Aplikasi ini mendukung dua mode: "
        "**grayscale** (langsung equalize) dan **berwarna** (equalize kanal "
        "luminance pada ruang warna YCrCb)."
    )

    st.markdown("### Rumus")
    st.latex(
        r"s_k = (L - 1) \cdot \sum_{j=0}^{k} \frac{n_j}{N}"
    )
    st.markdown(
        "- `s_k` = intensitas baru untuk tingkat `k`\n"
        "- `L` = jumlah level intensitas (256 untuk 8-bit)\n"
        "- `n_j` = jumlah piksel dengan intensitas `j`\n"
        "- `N` = total piksel citra\n"
        "- `Σ n_j / N` = CDF (Cumulative Distribution Function) ternormalisasi"
    )

    st.divider()

    st.markdown("### Implementasi Grayscale")
    st.code(
        "if len(image.shape) == 2:\n"
        "    return cv2.equalizeHist(image)",
        language="python",
    )
    st.info(
        "`cv2.equalizeHist` bekerja dengan cara menghitung histogram citra, "
        "lalu menghitung CDF (fungsi distribusi kumulatif) dari histogram "
        "tersebut. Setiap nilai intensitas dipetakan ke nilai baru berdasarkan "
        "posisinya di CDF: intensitas yang jarang muncul akan direntangkan, "
        "sedangkan intensitas yang sering muncul akan dirapatkan. Hasilnya, "
        "histogram citra menjadi lebih rata dan kontras meningkat. Fungsi ini "
        "hanya menerima citra **single-channel** (grayscale), sehingga citra "
        "berwarna harus diproses per kanal atau melalui ruang warna tertentu."
    )

    st.divider()

    st.markdown("### Implementasi Berwarna (YCrCb)")
    st.code(
        "ycrcb = cv2.cvtColor(image, cv2.COLOR_RGB2YCrCb)\n"
        "y, cr, cb = cv2.split(ycrcb)\n"
        "y_eq = cv2.equalizeHist(y)\n"
        "merged = cv2.merge([y_eq, cr, cb])\n"
        "return cv2.cvtColor(merged, cv2.COLOR_YCrCb2RGB)",
        language="python",
    )
    st.info(
        "Untuk citra berwarna, equalization **tidak** dilakukan langsung pada "
        "kanal R, G, dan B secara terpisah, karena itu akan merusak "
        "keseimbangan warna dan menghasilkan warna yang aneh. Sebagai gantinya, "
        "citra dikonversi ke ruang warna **YCrCb** yang memisahkan informasi "
        "**luminance** (Y = kecerahan) dari **chrominance** (Cr, Cb = warna). "
        "Hanya kanal Y yang di-equalize, sedangkan Cr dan Cb dibiarkan utuh. "
        "Setelah itu, ketiga kanal digabung kembali dan dikonversi balik ke "
        "RGB. Dengan cara ini, kontras kecerahan meningkat tanpa mengubah "
        "warna asli citra."
    )

    st.divider()

    st.markdown("### Mengapa YCrCb, Bukan HSV?")
    st.markdown(
        "- **YCrCb** memisahkan luminance (Y) dari chrominance (Cr, Cb) — "
        "ideal untuk operasi yang hanya menyentuh kecerahan\n"
        "- **HSV** memisahkan hue (H) dari saturation (S) dan value (V) — "
        "lebih cocok untuk segmentasi warna\n"
        "- **Lab** memisahkan lightness (L) dari a/b — juga bisa dipakai, "
        "tetapi YCrCb lebih cepat dan sudah umum untuk equalization"
    )


# ============================================================
# 14. MIRRORING
# ============================================================

def doc_mirroring() -> None:
    st.markdown("## Mirroring")
    st.markdown(
        "Membalik citra secara horizontal, vertikal, atau keduanya. Operasi "
        "ini adalah transformasi geometri paling sederhana dan sering dipakai "
        "untuk augmentasi data, koreksi orientasi, atau efek kreatif."
    )

    st.markdown("### Rumus")
    st.markdown("**Horizontal flip** (cermin kiri-kanan):")
    st.latex(r"g(x,y) = f(W - 1 - x, \; y)")
    st.markdown("**Vertical flip** (cermin atas-bawah):")
    st.latex(r"g(x,y) = f(x, \; H - 1 - y)")
    st.markdown("**Keduanya** (setara rotasi 180°):")
    st.latex(r"g(x,y) = f(W - 1 - x, \; H - 1 - y)")
    st.markdown(
        "- `W` = lebar citra, `H` = tinggi citra\n"
        "- Pengurangan 1 karena indeks piksel dimulai dari 0, bukan 1"
    )

    st.divider()

    st.markdown("### Implementasi")
    st.code(
        "if mode == \"Horizontal\":\n"
        "    return cv2.flip(image, 1)\n"
        "if mode == \"Vertical\":\n"
        "    return cv2.flip(image, 0)\n"
        "# Keduanya\n"
        "return cv2.flip(image, -1)",
        language="python",
    )
    st.info(
        "`cv2.flip` bekerja dengan cara membaca piksel dari citra sumber pada "
        "posisi yang dicerminkan, lalu menuliskannya ke citra output. "
        "Parameter kedua menentukan arah: **1** untuk horizontal (kolom "
        "dibalik, baris tetap), **0** untuk vertikal (baris dibalik, kolom "
        "tetap), dan **-1** untuk keduanya sekaligus — yang setara dengan "
        "rotasi 180°. Operasi ini tidak mengubah nilai piksel sama sekali, "
        "hanya memindahkan posisinya, sehingga tidak ada informasi warna yang "
        "hilang dan tidak diperlukan interpolasi."
    )


# ============================================================
# 15. ROTATION
# ============================================================

def doc_rotation() -> None:
    st.markdown("## Rotation")
    st.markdown(
        "Memutar citra terhadap titik pusat dengan sudut tertentu. Sudut "
        "positif berarti rotasi berlawanan arah jarum jam, sudut negatif "
        "berarti searah jarum jam. Rentang sudut yang tersedia adalah "
        "**-180° hingga 180°**."
    )

    st.markdown("### Rumus")
    st.markdown("**Matriks rotasi 2D:**")
    st.latex(
        r"R(\theta) = \begin{bmatrix}"
        r"\cos\theta & -\sin\theta \\"
        r"\sin\theta & \cos\theta"
        r"\end{bmatrix}"
    )
    st.markdown("**Transformasi titik:**")
    st.latex(
        r"\begin{bmatrix} x' \\ y' \end{bmatrix} = "
        r"R(\theta) \begin{bmatrix} x \\ y \end{bmatrix}"
    )
    st.markdown("**Matriks affine lengkap (OpenCV):**")
    st.latex(
        r"M = \begin{bmatrix}"
        r"\alpha & \beta & (1-\alpha)\,c_x - \beta\,c_y \\"
        r"-\beta & \alpha & \beta\,c_x + (1-\alpha)\,c_y"
        r"\end{bmatrix}"
    )
    st.markdown(
        "- `α = scale · cos θ`, `β = scale · sin θ`\n"
        "- `(c_x, c_y)` = pusat rotasi (`w//2, h//2`)\n"
        "- `scale` = faktor skala (di kode kamu = `1.0`, tidak ada penskalaan)"
    )

    st.divider()

    st.markdown("### Implementasi")
    st.code(
        "angle = st.sidebar.slider(\"Sudut (derajat)\", -180, 180, 0)\n"
        "h, w = image.shape[:2]\n"
        "center = (w // 2, h // 2)\n"
        "matrix = cv2.getRotationMatrix2D(center, angle, 1.0)\n"
        "return cv2.warpAffine(image, matrix, (w, h))",
        language="python",
    )
    st.info(
        "`cv2.getRotationMatrix2D` bekerja dengan cara membangun matriks "
        "affine 2×3 yang menggabungkan rotasi dan translasi. Rotasi murni "
        "akan memutar citra terhadap titik asal `(0,0)`, sehingga citra bisa "
        "keluar dari frame. Karena itu, matriks ini secara otomatis "
        "menambahkan translasi agar rotasi terjadi di sekitar **pusat citra** "
        "`(w//2, h//2)`. Setelah matriks dibentuk, `cv2.warpAffine` "
        "menerapkannya ke setiap piksel: posisi baru dihitung, lalu nilai "
        "piksel diambil dari posisi lama menggunakan interpolasi. Karena "
        "posisi baru tidak selalu jatuh tepat di grid piksel, interpolasi "
        "linear (default) digunakan untuk menghitung nilai di antara piksel. "
        "Parameter `scale = 1.0` berarti ukuran citra tidak berubah."
    )

    st.divider()

    st.markdown("### Catatan: Sudut dan Arah")
    st.markdown(
        "- **Sudut positif** → rotasi berlawanan arah jarum jam (counter-clockwise)\n"
        "- **Sudut negatif** → rotasi searah jarum jam (clockwise)\n"
        "- **Sudut 0°** → citra tidak berubah\n"
        "- **Sudut ±180°** → citra terbalik (setara flip kedua sumbu)\n"
        "- **Sudut 90°** → citra miring; karena frame output tetap `(w, h)`, "
        "sudut citra akan terpotong di pojok"
    )

# ============================================================
# MAIN
# ============================================================

# ============================================================
# MAIN
# ============================================================

def main() -> None:
  st.markdown('<span class="ipt-back-btn-marker"></span>', unsafe_allow_html=True)
  if st.button("Kembali ke Menu"):
    st.switch_page("home.py")

  st.title("Pengolahan Citra - Dokumentasi")

  with st.container(border=True):
    st.markdown(
        '<div class="ipt-col-header">Dokumentasi Fitur</div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div class="ipt-styled-select"></div>', unsafe_allow_html=True)
    kategori = st.selectbox(
        "Dokumentasi Fitur",
        KATEGORI,
        key="doc_pilih_fitur",
        label_visibility="collapsed",
    )

  st.divider()

  dispatch = {
      "Grayscale": doc_grayscale,
      "Negative": doc_negative,
      "Brightness": doc_brightness,
      "Thresholding": doc_thresholding,
      "Equalization": doc_equalization,
      "Edge Detection": doc_edge_detection,
      "Contrast": doc_contrast,
      "Noise": doc_noise,
      "Smoothing": doc_smoothing,
      "Sharpening": doc_sharpening,
      "Emboss": doc_emboss,
      "Thresholding Double": doc_thresholding_double,
      "Convolution": doc_convolution,
      "Mirroring": doc_mirroring,
      "Rotation": doc_rotation,
  }
  dispatch[kategori]()

if __name__ == "__main__":
  main()