import streamlit as st

st.set_page_config(
    page_title="나의 첫 Streamlit 앱",
    page_icon="🍎",
    layout="wide",
)

st.title("🍎 Mac에서 실행하는 첫 Streamlit 앱")
st.write("Homebrew, Git, uv, Streamlit 설치 완료!")

name = st.text_input("이름을 입력하세요")

if name:
    st.success(f"{name}님, Streamlit 앱 실행 성공입니다!")
    