"""Menampilkan index.html (versi 3D) sebagai aplikasi Streamlit. Jalankan dengan: streamlit run app.py"""

from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Seoul Bike versi 3D", page_icon="🚲", layout="wide")

# Halaman dibuat memenuhi layar, tanpa header dan jarak bawaan Streamlit
st.html("""<style>
  [data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"] {display: none;}
  .block-container {padding: 0 !important; max-width: none !important;}
  [data-testid="stMain"] {overflow: hidden;}
  iframe {position: fixed; inset: 0; width: 100vw !important; height: 100dvh !important; border: 0;}
</style>""")

halaman = (Path(__file__).resolve().parent / "index.html").read_text(encoding="utf-8")
components.html(halaman, height=900, scrolling=True)
