from pathlib import Path
import streamlit as st

ROOT_DIR = Path(__file__).resolve().parent
STYLE_FILE = ROOT_DIR / "assets" / "style.css"

# Konfigurasi global — harus menjadi perintah Streamlit pertama
st.set_page_config(
    page_title="Image Processing Toolkit",
    page_icon="🖼️",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def load_global_css() -> None:
  """Muat stylesheet utama untuk seluruh halaman."""
  if STYLE_FILE.is_file():
    css = STYLE_FILE.read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
  else:
    st.warning("File assets/style.css tidak ditemukan.")


load_global_css()

# Daftarkan halaman aplikasi
pages = {
    "Menu Utama": [st.Page("home.py", title="Beranda", default=True)],
    "Pengolahan Citra": [
        st.Page("galery.py", title="Galeri Gambar"),
        st.Page("realtime.py", title="Kamera Real-Time"),
        st.Page("documentation.py", title="Dokumentasi Fitur"),
    ],
}

# Jalankan navigasi
pg = st.navigation(pages)
pg.run()