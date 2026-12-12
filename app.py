from pathlib import Path

import streamlit as st

st.set_page_config(page_title="GraamSaathi AI", page_icon="🌱", layout="wide")
st.html("""<style>
header[data-testid="stHeader"] {display: none;}
.block-container {padding: 0; max-width: 100%;}
</style>""")

# Only our own static file is embedded; never pass user input here.
page = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
st.iframe(page, height=800)
