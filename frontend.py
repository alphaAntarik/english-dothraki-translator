import streamlit as st
import requests

API_URL = st.sidebar.text_input('API base URL', value='http://localhost:5000')

st.title('Dothraki to English Translator')
text = st.text_area('Text to translate', height=200)

col1, col2 = st.columns([1,1])
with col1:
    if st.button('Translate'):
        if not text.strip():
            st.warning('Enter some text first')
        else:
            try:
                resp = requests.post(f'{API_URL}/translate', json={'text': text}, timeout=30)
                if resp.status_code == 200:
                    out = resp.json().get('translation')
                    st.success('Translation')
                    st.write(out)
                else:
                    st.error(f'API error {resp.status_code}: {resp.text}')
            except Exception as e:
                st.error(f'Error calling API: {e}')

with col2:
    if st.button('Clear'):
        st.experimental_rerun()

st.sidebar.markdown('---')
st.sidebar.markdown('Notes:\n- Make sure the Flask API is running (default `http://localhost:5000`).\n- If the model is big, first start the Flask app and wait until it finishes loading.')