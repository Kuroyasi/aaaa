
import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="모바일 프로필 카드 데모",
    page_icon="🪪",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Noto Sans KR', sans-serif;
}

.stApp {
    background: #eef0f3;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 520px;
    padding: 1rem 1rem 2rem;
}

.top {
    padding: 16px 22px 0;
    background: linear-gradient(#e6e7e9, #f1f2f4);
    border-radius: 20px 20px 0 0;
}

.progress {
    display: flex;
    gap: 4px;
    height: 4px;
    margin-bottom: 18px;
}

.progress span {
    flex: 1;
    background: white;
    border-radius: 8px;
}

.header {
    display: flex;
    align-items: center;
    gap: 12px;
    padding-bottom: 22px;
}

.avatar {
    width: 42px;
    height: 42px;
    border-radius: 50%;
    background: linear-gradient(135deg,#aab6c3,#536477);
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 20px;
}

.headcopy {
    flex: 1;
    color: #555;
}

.headcopy strong {
    display: block;
    color: #252a31;
    font-size: 15px;
}

.demo-pill {
    color: white;
    background: #202b3d;
    border-radius: 20px;
    padding: 8px 11px;
    font-size: 10px;
    font-weight: 800;
}

.card {
    margin: 22px 8px 0;
    background: white;
    border-radius: 22px;
    box-shadow: 0 8px 18px #0002;
    overflow: hidden;
    position: relative;
}

.card-inner {
    padding: 28px 26px 20px;
    position: relative;
}

.watermark {
    position: absolute;
    inset: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    transform: rotate(-25deg);
    color: #e6394630;
    font-size: clamp(28px, 8vw, 44px);
    font-weight: 800;
    pointer-events: none;
    z-index: 2;
}

.card-type {
    text-align: center;
    color: #6d7480;
    font-size: 12px;
    letter-spacing: 2px;
    margin-bottom: 18px;
}

.photo {
    width: 118px;
    height: 142px;
    margin: 0 auto 25px;
    border-radius: 8px;
    background: linear-gradient(145deg,#c8dced,#8eb2d1);
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 48px;
}

.name {
    font-size: 31px;
    font-weight: 800;
    margin: 0 0 20px;
    color: #111;
}

.info {
    font-size: 15px;
    line-height: 1.85;
    color: #313944;
}

.muted {
    color: #9097a1;
}

.rule {
    height: 1px;
    background: #eceef1;
    margin: 20px 0;
}

.meta {
    display: flex;
    justify-content: space-between;
    color: #858b94;
    font-size: 12px;
}

.status {
    color: #398bca;
    font-weight: 700;
}

.bar {
    height: 8px;
    background: #d7d9dc;
    border-radius: 20px;
    margin: 20px 0 10px;
    overflow: hidden;
}

.bar div {
    width: 82%;
    height: 100%;
    background: linear-gradient(90deg,#66a9e9,#6946ef);
}

.remaining {
    font-size: 13px;
    color: #9aa0a8;
}

.remaining b {
    color: #398acb;
}

.timestamp {
    text-align: center;
    color: #9ba0a8;
    font-size: 12px;
    margin-top: 18px;
}

.fake-button {
    background: #222;
    color: white;
    text-align: center;
    padding: 17px;
    font-size: 17px;
}

.notice {
    text-align: center;
    color: #777e88;
    font-size: 11px;
    padding: 16px 22px 24px;
    line-height: 1.6;
}

div[data-testid="stTabs"] button {
    font-size: 16px;
}

div[data-testid="stExpander"] {
    background: white;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


now = datetime.now().strftime("%Y년 %m월 %d일 %H:%M")

st.markdown("""
<div class="top">
    <div class="progress">
        <span></span><span></span><span></span>
        <span></span><span></span><span></span>
    </div>

    <div class="header">
        <div class="avatar">✦</div>
        <div class="headcopy">
            <strong>모바일 프로필</strong>
            <small>디지털 카드 미리보기</small>
        </div>
        <div class="demo-pill">DEMO</div>
    </div>
</div>
""", unsafe_allow_html=True)


tab1, tab2 = st.tabs([
    "주민등록증",
    "운전면허증"
])

def render_card(name, label, location, code, symbol, time_text):

    st.markdown(f"""
    <div class="card">


        <div class="card-inner">

            <div class="card-type">
                DIGITAL PROFILE CARD
            </div>

            <div class="photo">
                {symbol}
            </div>

            <h1 class="name">
                {name}
            </h1>

            <div class="info">
                <div>
                    {label} ·
                    <span class="muted">{code}</span>
                </div>

                <div>{location}</div>
				<div> 2007.06.11</div>
                <div class="muted">
                    남양주시장
                </div>
            </div>

            <div class="rule"></div>

            <div class="meta">
                <span>카드 상태</span>
                <span class="status">미리보기</span>
            </div>

            <div class="bar">
                <div></div>
            </div>

            <div class="remaining">
                표시 예시 <b>26초</b>
            </div>

            <div class="timestamp">
                {now}
            </div>

        </div>

        <div class="fake-button">
            상세정보 보기
        </div>

    </div>
    """, unsafe_allow_html=True)


with tab1:

    render_card(
        "유도건",
        "경기도 남양주시",
        "070611-",
        "☺"
    )


with tab2:

    render_card(
        "김샘플",
        "멤버 번호",
        "가상 소속 · 샘플 클럽",
        "SAMPLE-000",
        "♙"
    )




st.markdown("""

""", unsafe_allow_html=True)
