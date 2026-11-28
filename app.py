from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Прикамье: Химпром Tale", page_icon="🏭", layout="wide", initial_sidebar_state="collapsed")

# Полноэкранная игровая область. Сам HTML — локальный доверенный файл проекта.
st.markdown("""
<style>
  [data-testid="stHeader"] { display: none; }
  [data-testid="stToolbar"] { display: none; }
  [data-testid="stDecoration"] { display: none; }
  [data-testid="stMain"] { background: #02050c; }
  [data-testid="stMainBlockContainer"] { padding: 0 !important; max-width: 450px; }
  iframe[title="Игра Прикамье"] { height: 100dvh !important; border: 0; display: block; }
  [data-testid="stElementContainer"]:has(iframe[title="Игра Прикамье"]) { height: 100dvh !important; }
  [data-testid="stVerticalBlock"] { gap: 0; }
</style>
""", unsafe_allow_html=True)

game = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
st.iframe(game, width="stretch", height=760, alt="Игра Прикамье")
