from pathlib import Path
import streamlit as st

ROOT_DIR = Path(__file__).resolve().parent
STYLE_FILE = ROOT_DIR / "assets" / "style.css"

def load_global_css():
    if STYLE_FILE.is_file():
        css = STYLE_FILE.read_text(encoding="utf-8")
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
    else:
        st.warning("File assets/style.css tidak ditemukan.")

load_global_css()

pg = st.navigation([
    st.Page("home.py", title="Beranda", icon=":material/home:"),
    st.Page("galery.py", title="Galeri", icon=":material/photo_library:"),
    st.Page("realtime.py", title="Kamera Langsung", icon=":material/photo_camera:"),
    st.Page("documentation.py", title="Dokumentasi", icon=":material/menu_book:"),
])
pg.run()