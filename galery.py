from contextlib import contextmanager
import importlib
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


@contextmanager
def sidebar_to_container(target_container):
  """Arahkan pemanggilan st.sidebar.* sementara ke container di halaman utama."""
  original_sidebar = st.sidebar
  st.sidebar = target_container
  try:
    yield
  finally:
    st.sidebar = original_sidebar


st.title("Pengolahan Citra - Galeri")

if st.button("Kembali ke Menu"):
  st.switch_page("home.py")

with st.container(border=True):
  top_col1, top_col2 = st.columns([1.2, 1.2], gap="large")
  with top_col1:
    fitur_nama = st.selectbox(
        "Pilih Fitur",
        list(FEATURES.keys()),
        key="galeri_pilih_fitur",
    )
  with top_col2:
    uploaded = st.file_uploader(
        "Upload Gambar",
        type=["png", "jpg", "jpeg", "bmp"],
        key="galeri_upload_gambar",
    )

  # Area khusus menampung slider/selectbox bawaan masing-masing modul fitur
  param_panel = st.container()

if uploaded is not None:
  file_bytes = np.frombuffer(uploaded.read(), np.uint8)
  img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

  if img is None:
    st.error("Gambar tidak dapat dibaca.")
    st.stop()

  img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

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
  st.info("Silakan upload gambar terlebih dahulu.")