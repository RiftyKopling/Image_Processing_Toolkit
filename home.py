from __future__ import annotations
import base64
from pathlib import Path
from datetime import datetime

import cv2
import numpy as np
import streamlit as st
import streamlit.components.v1 as components

ROOT_DIR = Path(__file__).resolve().parent
ASSET_DIR = ROOT_DIR / "assets" / "beranda"

# Warna RGB untuk placeholder gambar; seluruhnya berasal dari palet UI.
PALETTE_RGB = {
    "dusk_blue": (61, 90, 128),
    "powder_blue": (152, 193, 217),
    "light_cyan": (224, 251, 252),
    "jet_black": (41, 50, 65),
    "deep_space_blue": (0, 48, 73),
    "sunflower_gold": (252, 191, 73),
    "vanilla_custard": (234, 226, 183),
}

FEATURES = (
    {
        "id": "grayscale",
        "title": "Grayscale",
        "description": (
            "Ubah gambar berwarna menjadi keabuan untuk menonjolkan "
            "bentuk dan detail tanpa distraksi warna."
        ),
    },
    {
        "id": "negative",
        "title": "Negative",
        "description": (
            "Balik intensitas piksel untuk menghasilkan efek negatif "
            "dan melihat gambar dengan tampilan berbeda."
        ),
    },
    {
        "id": "thresholding",
        "title": "Thresholding",
        "description": (
            "Pisahkan objek dari latar berdasarkan ambang intensitas "
            "untuk menghasilkan citra biner."
        ),
    },
)


def make_placeholder_png(image_id: str) -> bytes:
  """Buat ilustrasi placeholder sederhana dengan warna dari palet."""
  width, height = 720, 480
  rgb = np.full(
      (height, width, 3),
      PALETTE_RGB["deep_space_blue"],
      dtype=np.uint8,
  )

  cv2.rectangle(
      rgb,
      (55, 65),
      (665, 415),
      PALETTE_RGB["dusk_blue"],
      thickness=-1,
  )
  cv2.circle(
      rgb,
      (360, 190),
      82,
      PALETTE_RGB["sunflower_gold"],
      thickness=-1,
  )
  cv2.rectangle(
      rgb,
      (135, 300),
      (585, 330),
      PALETTE_RGB["powder_blue"],
      thickness=-1,
  )

  if image_id.endswith("_after"):
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    if image_id.startswith("grayscale"):
      rgb = cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)
    elif image_id.startswith("negative"):
      rgb = cv2.cvtColor(255 - gray, cv2.COLOR_GRAY2RGB)
    elif image_id.startswith("thresholding"):
      _, binary = cv2.threshold(
          gray,
          115,
          255,
          cv2.THRESH_BINARY,
      )
      rgb = cv2.cvtColor(binary, cv2.COLOR_GRAY2RGB)

  label = "CONTOH CITRA"
  text_size = cv2.getTextSize(
      label,
      cv2.FONT_HERSHEY_SIMPLEX,
      1.0,
      2,
  )[0]
  text_x = (width - text_size[0]) // 2

  cv2.putText(
      rgb,
      label,
      (text_x, 455),
      cv2.FONT_HERSHEY_SIMPLEX,
      1.0,
      PALETTE_RGB["light_cyan"],
      2,
      cv2.LINE_AA,
  )

  success, encoded = cv2.imencode(
      ".png",
      cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR),
  )
  if not success:
    raise RuntimeError("Gagal membuat gambar placeholder.")

  return encoded.tobytes()


def get_image_data_uri(image_id: str) -> str:
  """Ambil aset gambar atau buat placeholder jika aset belum tersedia."""
  ASSET_DIR.mkdir(parents=True, exist_ok=True)

  for extension, mime_type in (
      (".jpg", "image/jpeg"),
      (".jpeg", "image/jpeg"),
      (".png", "image/png"),
      (".bmp", "image/bmp"),
      (".tif", "image/tif"),
  ):
    image_path = ASSET_DIR / f"{image_id}{extension}"
    if image_path.is_file():
      encoded = base64.b64encode(image_path.read_bytes()).decode("ascii")
      return f"data:{mime_type};base64,{encoded}"

  encoded = base64.b64encode(make_placeholder_png(image_id)).decode("ascii")
  return f"data:image/png;base64,{encoded}"


def render_hero() -> None:
  """Tampilkan pengenalan aplikasi dan dua tautan utama."""
  st.markdown(
      """
        <section class="hero-section">
            <p class="hero-eyebrow">IMAGE PROCESSING TOOLKIT</p>
            <h1 class="hero-title">
                Eksplorasi Pengolahan
                <span class="highlight">Citra Digital</span>
            </h1>
            <p class="hero-subtitle">
                Pelajari dan coba berbagai teknik pengolahan citra digital
                melalui fitur yang mudah digunakan dan interaktif. Atur threshold, konvolusi, 
                histogram, dan transformasi citra secara visual tanpa repot menulis kode berulang.
            </p>
        </section>
        """,
      unsafe_allow_html=True,
  )

  with st.container(key="hero_actions"):
    left, right = st.columns(2, gap="medium")
    with left:
      st.page_link(
          "galery.py",
          label="Mulai di Galeri Gambar",
          icon=":material/photo_library:",
          use_container_width=True,
      )
    with right:
      st.page_link(
          "realtime.py",
          label="Mulai Kamera Langsung",
          icon=":material/photo_camera:",
          use_container_width=True,
      )


def render_slider(feature_id: str, title: str) -> None:
  """Tampilkan slider before/after dengan CSS mandiri di dalam iframe."""
  before_uri = get_image_data_uri(f"{feature_id}_before")
  after_uri = get_image_data_uri(f"{feature_id}_after")

  slider_html = f"""
    <!doctype html>
    <html lang="id">
      <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <script
          defer
          src="https://cdn.jsdelivr.net/npm/img-comparison-slider@8.0.6/dist/index.js">
        </script>
        <style>
          :root {{
            --dusk-blue: #3D5A80;
            --powder-blue: #98C1D9;
            --light-cyan: #E0FBFC;
            --jet-black: #293241;
            --deep-space-blue: #003049;
            --vanilla-custard: #EAE2B7;
          }}

          * {{
            box-sizing: border-box;
            font-family: Arial, Helvetica, sans-serif;
          }}

          html,
          body {{
            width: 100%;
            height: 100%;
            margin: 0;
            padding: 0;
            overflow: hidden;
            background: transparent;
          }}

          .slider-frame {{
            position: relative;
            width: 100%;
            height: 288px;
            padding-top: 8px;
          }}

          img-comparison-slider {{
            display: block;
            width: 100%;
            height: 270px;
            overflow: hidden;
            border: 1px solid var(--dusk-blue);
            border-radius: 12px;
            --divider-width: 3px;
            --divider-color: var(--vanilla-custard);
            --default-handle-color: var(--vanilla-custard);
            --default-handle-opacity: 1;
            --default-handle-width: 44px;
          }}

          img-comparison-slider img {{
            display: block;
            width: 100%;
            height: 270px;
            object-fit: cover;
          }}

          .slider-label {{
            position: absolute;
            z-index: 2;
            top: 18px;
            padding: 6px 10px;
            border: 1px solid var(--dusk-blue);
            border-radius: 999px;
            background: var(--jet-black);
            color: var(--light-cyan);
            font-size: 12px;
            font-weight: 700;
            line-height: 1.2;
            pointer-events: none;
          }}

          .slider-label-before {{
            left: 10px;
          }}

          .slider-label-after {{
            right: 10px;
          }}
        </style>
      </head>
      <body>
        <div class="slider-frame">
          <img-comparison-slider>
            <img
              slot="first"
              src="{before_uri}"
              alt="{title} sebelum"
            >
            <img
              slot="second"
              src="{after_uri}"
              alt="{title} sesudah"
            >
          </img-comparison-slider>
          <span class="slider-label slider-label-before">Sebelum</span>
          <span class="slider-label slider-label-after">Sesudah</span>
        </div>
      </body>
    </html>
    """

  components.html(
      slider_html,
      height=294,
      scrolling=False,
  )


def render_feature_card(feature: dict[str, str]) -> None:
  """Tampilkan satu kartu fitur dan slider perbandingan dengan tinggi seragam."""
  with st.container(border=True):
    st.markdown(f"#### {feature['title']}")
    st.markdown(
        f'<div class="feature-description">{feature["description"]}</div>',
        unsafe_allow_html=True,
    )
    render_slider(feature["id"], feature["title"])


def render_feature_overview() -> None:
  """Tampilkan tiga kartu fitur unggulan."""
  st.markdown(
      """
        <div class="features-intro">
            <h3 class="features-heading">Contoh Fitur</h3>
            <p class="features-subheading">
                Kenali beberapa teknik pengolahan citra yang tersedia di dalam aplikasi.
            </p>
        </div>
        """,
      unsafe_allow_html=True,
  )

  columns = st.columns(3, gap="large")
  for column, feature in zip(columns, FEATURES):
    with column:
      render_feature_card(feature)

  st.caption(
      "Sumber Citra: USC-SIPI Image Database, TestImages, Koleksi Citra "
      "Uji (Rinaldi Munir – STEI ITB), dan Waterloo Image Repository."
  )

def render_footer() -> None:
  """Tampilkan footer multi-kolom menggunakan st.columns bawaan Streamlit."""
  current_year = datetime.now().year
  st.divider()

  col_about, col_features, col_menu, col_team = st.columns(
        [1.5, 1.3, 1, 1.2],
        gap="large",
  )

  with col_about:
    st.markdown(
        '<p class="ipt-footer-title">Tentang Aplikasi</p>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<p class="ipt-footer-text"><strong>Image Processing Toolkit</strong>'
        " adalah ruang eksplorasi interaktif untuk mempelajari dan"
        " mempraktikkan berbagai teknik pengolahan citra digital secara"
        " visual. </p>",
        unsafe_allow_html=True,
    )
    st.markdown(
        '<p class="ipt-footer-text">Eksperimen langsung mengubah citra dari'
        " <em>grayscale</em>, <em>brightness</em>, <em>contrast</em>, hingga"
        " <em>negative</em> dan <em>thresholding</em> satu atau dua tingkat"
        " dalam tampilan yang mudah dipahami. Uji filter, analisis histogram,"
        " transformasi warna, hingga pemrosesan kamera langsung tanpa ribet.</p>",
        unsafe_allow_html=True,
    )
    st.markdown(
        '<p class="ipt-footer-text">Belajar pengolahan citra digital jadi jauh'
        " lebih seru, visual, dan praktis dalam satu tempat✨</p>",
        unsafe_allow_html=True,
    )

  with col_features:
      st.markdown(
          '<p class="ipt-footer-title">Fitur yang Tersedia</p>',
          unsafe_allow_html=True,
      )
      st.markdown(
              '<ul class="ipt-footer-links ipt-footer-list">'
              "<li>Grayscale, Negative &amp; Thresholding </li>"
              "<li> Brightness &amp; Contrast</li>"
              "<li><span>Noise, Smoothing &amp; Sharpening</span></li>"
              "<li><span>Edge Detection, Emboss &amp; Convolution</span></li>"
              "<li><span>Equalization, Mirroring &amp; Rotation</span></li>"
              "</ul>",
              unsafe_allow_html=True,
          )

  with col_menu:
      st.markdown(
          '<p class="ipt-footer-title">Menu</p>',
          unsafe_allow_html=True,
      )
      st.page_link("galery.py", label="Galeri")
      st.page_link("realtime.py", label="Kamera Langsung")
      st.page_link("documentation.py", label="Dokumentasi")

  with col_team:
      st.markdown(
          '<p class="ipt-footer-title">Informasi Tim Pengembang</p>',
          unsafe_allow_html=True,
      )
      st.markdown(
          '<p class="ipt-footer-text">Kode sumber proyek dan dokumentasi lengkap'
          " tersedia pada repositori GitHub.</p>",
          unsafe_allow_html=True,
      )
      st.link_button(
          "Lihat Repositori GitHub",
          url="https://github.com/RiftyKopling/Image_Processing_Toolkit",
          icon=":material/code:",
          use_container_width=True,
      )

  st.divider()
  st.markdown(
      f'<div class="ipt-footer-bottom">'
      f'<p class="ipt-footer-copyright">&copy; {current_year} <strong>Image Processing Toolkit</strong>. All Rights Reserved.</p>'
      f'<p class="ipt-footer-subcopy">Dibuat dengan Streamlit untuk Eksplorasi Pengolahan Citra Digital.</p>'
      f"</div>",
      unsafe_allow_html=True,
  )

def main() -> None:
  """Susun seluruh komponen halaman Beranda."""
  render_hero()
  render_feature_overview()
  render_footer()


main()