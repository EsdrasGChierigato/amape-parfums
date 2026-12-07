from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title='AMAPE PARFUMS', layout='wide', initial_sidebar_state='collapsed')
st.markdown('''<style>
[data-testid="stHeader"], [data-testid="stToolbar"], footer {display:none;}
[data-testid="stMainBlockContainer"], .block-container {padding:0!important;max-width:100%!important;}
iframe {display:block; height:100dvh!important; width:100%!important; border:0;}
</style>''', unsafe_allow_html=True)
html = Path(__file__).with_name('AMAPE_Parfums.html').read_text(encoding='utf-8')
components.html(html, height=1000, scrolling=True)
