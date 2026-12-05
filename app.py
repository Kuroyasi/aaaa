
import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="모바일 프로필 카드 데모",
    page_icon="📇",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Noto Sans KR', sans-serif;
}

.stApp {
    background: #edf0f4;
}

[data-testid="stHeader"],
[data-testid="stToolbar"] {
    background: transparent;
}

.block-container {
    max-width: 520px;
    padding: 1.2rem 1rem 2rem;
}

.top-panel {
    background: linear-gradient(135deg, #e5e8ec, #f7f8fa);
    border-radius: 22px;
    padding: 18px 20px;
    margin-bottom: 16px;
}

.progress {
    display: flex;
    gap: 4px;
    margin-bottom: 20px;
}

.progress span {
    height: 4px;
    flex: 1;
    border-radius: 8px;
    background: white;
}

.profile-header {
    display: flex;
    align-items: center;
    gap: 12px;
}

.avatar {
    width: 44px;
    height: 44px;
    min-width: 44px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 20px;
    background: linear-gradient(135deg, #aab6c3, #536477);
}

.header-text {
    flex: 1;
    color: #555;
}

.header-text strong {
    display: block;
    color: #252a31;
    font-size: 15px;
}

.header-text small {
    font-size: 12px;
}

.demo-label {
    color: white;
    background: #263448;
    border-radius: 20px;
    padding: 8px 12px;
    font-size: 10px;
    font-weight: 800;
}

.card {
    background: white;
    border-radius: 22px;
    margin: 10px 2px 0;
    overflow: hidden;
    position: relative;
    box-shadow: 0 8px 22px rgba(20, 30, 45, .10);
}

.card-content {
    position: relative;
    padding: 26px 25px 22px;
}

.watermark {
    position: absolute;
    inset: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    transform: rotate(-25deg);
    color: rgba(220, 55, 65, .14);
    font-size: clamp(27px, 7vw, 42px);
    font-weight: 800;
    letter-spacing: 2px;
    pointer-events: none;
    z-index: 2;
    white-space: nowrap;
}

.card-kind {
    color: #707987;
    font-size: 11px;
    text-align: center;
    letter-spacing: 2px;
    margin-bottom: 20px;
}

.photo-placeholder {
    width: 116px;
    height: 140px;
    border-radius: 9px;
    margin: 0 auto 23px;
    background: linear-gradient(145deg, #d3e3f0, #8eafca);
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 45px;
}

.person-name {
    font-size: 30px;
    font-weight: 800;
    color: #15191f;
    margin: 0 0 18px;
}

.info {
    color: #333d49;
    font-size: 14px;
    line-height: 1.9;
}

.muted {
    color: #929aa5;
}

.separator {
    height: 1px;
    background: #edf0f2;
    margin: 19px 0;
}

.status-line {
    display: flex;
    justify-content: space-between;
    color: #87909b;
    font-size: 12px;
}

.status-value {
    color: #3989c8;
    font-weight: 700;
}

.progress-track {
    height: 7px;
    border-radius: 20px;
    background: #e0e3e7;
    overflow: hidden;
    margin: 18px 0 9px;
}

.progress-fill {
    width: 82%;
    height: 100%;
    border-radius: 20px;
    background: linear-gradient(90deg, #70b5eb, #7654ec);
}

.timer-text {
    color: #929aa5;
    font-size: 12px;
}

.timer-text b {
    color: #3989c8;
}

.timestamp {
    text-align: center;
    color: #9aa1aa;
    font-size: 11px;
    margin-top: 17px;
}

.card-footer {
    background: #252a31;
    color: white;
    text-align: center;
    padding: 16px;
    font-size: 15px;
}

.notice {
    color: #657080;
    text-align: center;
    font-size: 11px;
    line-height: 1.7;
    padding: 17px 12px;
}

div[data-testid="stTabs"] button {
    font-size: 14px;
    font-weight: 600;
}

div[data-testid="stExpander"] {
    background: white;
    border-radius: 12px;
}

@media (max-width: 480px) {
    .block-container {
        padding-left: .7rem;
        padding-right: .7rem;
    }

    .card-content {
        padding: 23px 20px 20px;
    }
}
</style>
""", unsafe_allow_html=True)


# 상단 영역
st.markdown("""
<div class="top-panel">
    <div class="progress">
        <span></span><span></span><span></span>
        <span></span><span></span><span></span>
    </div>

    <div class="profile-header">
        <div class="avatar">✦</div>

        <div class="header-text">
            <strong>모바일 프로필</strong>
            <small>디지털 카드 미리보기</small>
        </div>

        <div class="demo-label">DEMO</div>
    </div>
</div>
""", unsafe_allow_html=True)


# 카드 출력 함수
def show_demo_card(
    name,
    category,
    location,
    sample_number,
    symbol,
    card_title
):
    current_time = datetime.now().strftime(
        "%Y년 %m월 %d일 %H:%M"
    )

    st.markdown(f"""
    <div class="card">
        <div class="watermark">
            SAMPLE · NOT VALID
        </div>

        <div class="card-content">
            <div class="card-kind">
                {card_title}
            </div>

            <div class="photo-placeholder">
                {symbol}
            </div>

            <div class="person-name">
                {name}
            </div>

            <div class="info">
                <div>
                    {category} ·
                    <span class="muted">
                        {sample_number}
                    </span>
                </div>

                <div>{location}</div>

                <div class="muted">
                    예시 데이터로 구성된 프로필입니다.
                </div>
            </div>

            <div class="separator"></div>

            <div class="status-line">
                <span>화면 상태</span>
                <span class="status-value">
                    미리보기
                </span>
            </div>

            <div class="progress-track">
                <div class="progress-fill"></div>
            </div>

            <div class="timer-text">
                디자인 표시 예시 <b>26초</b>
            </div>

            <div class="timestamp">
                {current_time}
            </div>
        </div>

        <div class="card-footer">
            카드 상세정보
        </div>
    </div>
    """, unsafe_allow_html=True)

    with st.expander("상세 설명 보기"):
        st.write(
            f"{name}이라는 가상 인물을 사용한 UI 디자인 예시입니다."
        )
        st.caption(
            "실제 신원 확인이나 공식 인증에 사용할 수 없습니다."
        )


# 카드 탭
tab_a, tab_b = st.tabs([
    "프로필 카드 A",
    "프로필 카드 B"
])

with tab_a:
    show_demo_card(
        name="유도건",
        category="샘플 프로필",
        location="경기도 남양주시",
        sample_number="DEMO-0000",
        symbol="☺",
        card_title="DIGITAL PROFILE CARD"
    )

with tab_b:
    show_demo_card(
        name="홍길동",
        category="가상 회원",
        location="가상 지역",
        sample_number="SAMPLE-000",
        symbol="♙",
        card_title="DIGITAL MEMBER CARD"
    )


# 하단 안내
st.markdown("""
<div class="notice">
    이 페이지는 가상 정보로 만든 디자인 데모입니다.<br>
    실제 주민등록증·운전면허증 또는 공식 인증 수단이 아닙니다.
</div>
""", unsafe_allow_html=True)
