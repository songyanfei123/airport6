import os
import streamlit as st
import requests
import pandas as pd

# ----------------------- PAGE CONFIG -----------------------
st.set_page_config(page_title="공항 데이터 조회 시스템", page_icon="✈️", layout="wide")

# ----------------------- CUSTOM CSS ------------------------
page_bg = """
<style>
body {
    background: linear-gradient(135deg, #e0f7fa, #ffffff);
    font-family: 'Noto Sans KR', sans-serif;
}
section.main > div {
    background: rgba(255, 255, 255, 0.85);
    padding: 2rem;
    border-radius: 15px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.05);
}
h1, h2, h3 {
    color: #003366;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# ----------------------- SIDEBAR -----------------------------
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2965/2965567.png", width=80)
    st.title("설정")
    st.subheader("🔑 API 인증 정보")
    api_key_input = st.text_input("AERODATABOX_KEY 입력", type="password", placeholder="RapidAPI Key 입력")
    account_no = st.text_input("계좌번호 (선택)", placeholder="예: 123-45-67890")
    st.markdown("---")
    st.subheader("📊 분석 설정")
    num_recommend = st.slider("조회할 공항 수", 1, 10, 5)
    min_scale = st.number_input("최소 트래픽 (단위: 백만 명)", min_value=0, value=100)
    st.markdown("---")
    st.caption("✈️ AeroDataBox API를 사용합니다.")

# ----------------------- MAIN CONTENT ------------------------
st.title("✈️ 공항 데이터 조회 시스템")
st.subheader("실시간 공항 정보 조회 및 분석 도구")
st.info("도시명 또는 공항 코드를 입력하고 조회를 시작하세요.")

st.markdown("""
### 🔍 이 도구는 무엇인가요?
이 시스템은 AeroDataBox API를 이용해 전 세계 공항의 주요 데이터를 실시간으로 조회할 수 있는 대시보드입니다.  
입력한 도시명이나 공항 코드를 기반으로 정보를 가져와 트래픽 규모, 위치, 활주로 정보를 확인할 수 있습니다.
""")

# ----------------------- AERODATABOX API ---------------------
API_KEY = st.secrets.get("AERODATABOX_KEY") or os.environ.get("AERODATABOX_KEY") or api_key_input
API_HOST = "aerodatabox.p.rapidapi.com"

def get_airports(term: str):
    if not API_KEY:
        st.warning("⚠️ AERODATABOX_KEY가 입력되지 않았습니다. 왼쪽 패널에 입력하세요.")
        return []
    headers = {"x-rapidapi-key": API_KEY, "x-rapidapi-host": API_HOST}
    url = f"https://{API_HOST}/airports/search/{term}/0/10"
    try:
        r = requests.get(url, headers=headers, timeout=20)
        if r.status_code != 200:
            st.error(f"API 요청 실패: {r.status_code}")
            return []
        js = r.json()
        return js.get("items", js if isinstance(js, list) else [])
    except Exception as e:
        st.error(f"요청 중 오류 발생: {e}")
        return []

st.markdown("### 🌍 공항 검색")
term = st.text_input("도시명 또는 공항 코드 입력", value="Seoul")

if st.button("검색 시작하기", use_container_width=True):
    results = get_airports(term)
    if not results:
        st.warning("검색 결과가 없습니다.")
    else:
        df = pd.DataFrame([{
            "이름": i.get("name"),
            "도시": i.get("municipalityName"),
            "국가": (i.get("country") or {}).get("name"),
            "IATA": i.get("iata"),
            "ICAO": i.get("icao"),
        } for i in results[:num_recommend]])
        st.success(f"{len(df)}개의 공항 정보를 가져왔습니다.")
        st.dataframe(df, use_container_width=True)

st.markdown("---")
st.caption("© 2025 AeroDataBox API • Designed by ChatGPT • Gradient theme: Blue-White")