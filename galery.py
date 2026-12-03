from contextlib import contextmanager
import importlib
from pathlib import Path
import cv2
import numpy as np
import streamlit as st
import utils

FEATURES = {
    "Grayscale": "fitur.grayscale",
    "Brightness": "fitur.brightness",
    "Contrast": "fitur.contrast",
    "Negative": "fitur.negative",
    "Thresholding": "fitur.thresholding",
    "Thresholding Double": "fitur.thresholding_double",
    "Noise": "fitur.noise",
    "Smoothing": "fitur.smoothing",
    "Sharpening": "fitur.sharpening",
    "Edge Detection": "fitur.edge_detection",
    "Emboss": "fitur.emboss",
    "Convolution": "fitur.convolution",
    "Equalization": "fitur.equalization",
    "Mirroring": "fitur.mirroring",
    "Rotation": "fitur.rotation",
}

PUSTAKA_DIR = Path(__file__).resolve().parent / "assets" / "pustaka"
PUSTAKA_DIR.mkdir(parents=True, exist_ok=True)
SUPPORTED_EXTS = {".png", ".jpg", ".jpeg", ".bmp"}


@contextmanager
def sidebar_to_container(target_container):
  """Arahkan pemanggilan st.sidebar.* sementara ke container di halaman utama."""
  original_sidebar = st.sidebar
  st.sidebar = target_container
  try:
    yield
  finally:
    st.sidebar = original_sidebar


def list_gambar_pustaka() -> list[Path]:
  """Ambil daftar file gambar yang tersedia di folder assets/pustaka."""
  if not PUSTAKA_DIR.is_dir():
    return []
  return sorted(
      p
      for p in PUSTAKA_DIR.iterdir()
      if p.is_file() and p.suffix.lower() in SUPPORTED_EXTS
  )


def baca_gambar_dari_path(path: Path) -> np.ndarray | None:
  """Baca file gambar dari disk dan konversi ke format RGB."""
  data = np.fromfile(str(path), dtype=np.uint8)
  img_bgr = cv2.imdecode(data, cv2.IMREAD_COLOR)
  if img_bgr is None:
    return None
  return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)

@st.dialog("Pustaka Gambar", width="large")
def dialog_pustaka_gambar() -> None:
  """Pop-up untuk memilih gambar sampel dari folder assets/pustaka."""
  daftar_gambar = list_gambar_pustaka()

  if not daftar_gambar:
    st.warning(
        "Belum ada gambar di folder `assets/pustaka/`. "
        "Tambahkan file gambar (PNG, JPG, JPEG, BMP) ke folder tersebut terlebih dahulu."
    )
    return

  st.caption("Pilih salah satu gambar sampel di bawah ini untuk diproses:")
  num_cols = 4
  cols = st.columns(num_cols, gap="small")

  for idx, img_path in enumerate(daftar_gambar):
    with cols[idx % num_cols]:
      with st.container(border=True):
        thumb = baca_gambar_dari_path(img_path)
        if thumb is not None:
          st.image(thumb, use_container_width=True)
        st.caption(img_path.stem.replace("_", " ").title())
        if st.button(
            "Pilih",
            key=f"pilih_pustaka_{img_path.name}",
            use_container_width=True,
        ):
          st.session_state["galeri_sumber"] = "pustaka"
          st.session_state["galeri_pustaka_path"] = str(img_path)
          st.session_state["galeri_last_upload_id"] = None
          st.rerun()

st.title("Pengolahan Citra - Galeri Gambar")

st.markdown('<span class="ipt-back-btn-marker"></span>', unsafe_allow_html=True)
if st.button("Kembali ke Menu"):
  st.switch_page("home.py")

with st.container(border=True):
  col_upload, col_pustaka, col_fitur = st.columns([1.2, 1.0, 1.1], gap="large")

  # Kolom 1 (Kiri): Upload Gambar
  with col_upload:
    st.markdown(
        '<div class="ipt-col-header">Upload Gambar</div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div class="ipt-styled-uploader"></div>', unsafe_allow_html=True)
    uploaded = st.file_uploader(
        "Upload Gambar",
        type=["png", "jpg", "jpeg", "bmp"],
        key="galeri_upload_gambar", 
        max_upload_size=50,
        label_visibility="collapsed",
    )

  # Kolom 2 (Tengah): Pustaka Gambar (Pop-up Dialog)
  with col_pustaka:
    st.markdown(
        '<div class="ipt-col-header">Pustaka Gambar</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="ipt-styled-pustaka-btn"></div>', unsafe_allow_html=True
    )
    if st.button(
        "Pilih dari Pustaka",
        key="btn_buka_pustaka",
        icon=":material/photo_library:",
        use_container_width=True,
    ):
      dialog_pustaka_gambar()

    if st.session_state.get("galeri_sumber") == "pustaka":
      aktif_path = Path(st.session_state.get("galeri_pustaka_path", ""))
      if aktif_path.is_file():
        st.caption(f"Terpilih: **{aktif_path.name}**")

  # Kolom 3 (Kanan): Pilih Fitur
  with col_fitur:
    st.markdown(
        '<div class="ipt-col-header">Pilih Fitur</div>', unsafe_allow_html=True
    )
    st.markdown('<div class="ipt-styled-select"></div>', unsafe_allow_html=True)
    fitur_nama = st.selectbox(
        "Pilih Fitur",
        list(FEATURES.keys()),
        key="galeri_pilih_fitur",
        label_visibility="collapsed",
    )

  # Area khusus menampung slider/selectbox bawaan masing-masing modul fitur
  param_panel = st.container()

# Tentukan sumber gambar aktif (Upload baru vs Pustaka)
img = None

if uploaded is not None:
  upload_id = f"{uploaded.name}_{uploaded.size}"
  if (
      st.session_state.get("galeri_last_upload_id") != upload_id
      or st.session_state.get("galeri_sumber") != "pustaka"
  ):
    st.session_state["galeri_sumber"] = "upload"
    st.session_state["galeri_last_upload_id"] = upload_id
    st.session_state["galeri_upload_bytes"] = uploaded.getvalue()

if st.session_state.get("galeri_sumber") == "upload" and st.session_state.get(
    "galeri_upload_bytes"
):
  file_bytes = np.frombuffer(
      st.session_state["galeri_upload_bytes"], np.uint8
  )
  img_bgr = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
  if img_bgr is None:
    st.error("Gambar tidak dapat dibaca.")
    st.stop()
  img = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)

elif st.session_state.get("galeri_sumber") == "pustaka":
  pustaka_path = Path(st.session_state.get("galeri_pustaka_path", ""))
  if pustaka_path.is_file():
    img = baca_gambar_dari_path(pustaka_path)
    if img is None:
      st.error("Gambar dari pustaka tidak dapat dibaca.")
      st.stop()

if img is not None:
  mod = importlib.import_module(FEATURES[fitur_nama])
  with sidebar_to_container(param_panel):
    hasil = mod.run(img)

  col1, col2 = st.columns(2, gap="large")

  with col1:
    st.subheader("Citra Asli")
    st.image(img, use_container_width=True)
    utils.tampil_histogram(img)

  with col2:
    st.subheader("Citra Hasil")
    st.image(hasil, use_container_width=True)
    utils.tampil_histogram(hasil)

  png_bytes = utils.ke_png_bytes(hasil)

  st.download_button(
      "Simpan Hasil",
      data=png_bytes,
      file_name=f"hasil_{fitur_nama.lower().replace(' ', '_')}.png",
      mime="image/png",
  )
else:
  st.warning("Silakan upload gambar atau pilih dari pustaka terlebih dahulu.")