import streamlit as st

st.set_page_config(
    page_title="MBTI 스트레스 해소 추천",
    page_icon="🌿",
    layout="centered"
)

st.title("🌿 MBTI 스트레스 해소 추천")
st.subheader("💡 당신에게 딱 맞는 힐링 방법을 찾아보세요!")

st.write("MBTI를 선택하면 운동 🏃‍♂️, 독서 📚 등 다양한 스트레스 해소 방법을 추천해드립니다 😊")

# MBTI 선택
mbti = st.selectbox(
    "🧠 MBTI를 선택하세요",
    [
        "INTJ","INTP","ENTJ","ENTP",
        "INFJ","INFP","ENFJ","ENFP",
        "ISTJ","ISFJ","ESTJ","ESFJ",
        "ISTP","ISFP","ESTP","ESFP"
    ]
)

# 추천 데이터
solutions = {
    "INTJ": {
        "exercise": "🏃‍♂️ 조용한 러닝이나 홈트",
        "reading": "📚 철학/자기계발서 읽기",
        "extra": "🧩 전략 게임, 계획 세우기"
    },
    "INTP": {
        "exercise": "🚶 산책하며 생각 정리",
        "reading": "📚 과학/심리학 책",
        "extra": "💻 새로운 아이디어 탐구"
    },
    "ENTJ": {
        "exercise": "🏋️‍♂️ 웨이트 트레이닝",
        "reading": "📚 성공/리더십 책",
        "extra": "📊 목표 설정 & 성취"
    },
    "ENTP": {
        "exercise": "🚴‍♂️ 자전거 타기",
        "reading": "📚 다양한 분야 잡학서",
        "extra": "🗣️ 토론이나 새로운 경험"
    },
    "INFJ": {
        "exercise": "🧘‍♀️ 요가 & 명상",
        "reading": "📚 감성적인 소설",
        "extra": "🎧 음악 감상하며 휴식"
    },
    "INFP": {
        "exercise": "🌿 자연 속 산책",
        "reading": "📚 힐링 에세이",
        "extra": "🎨 그림 그리기"
    },
    "ENFJ": {
        "exercise": "🤸‍♂️ 친구와 함께 운동",
        "reading": "📚 인간관계/성장 도서",
        "extra": "💬 사람들과 대화"
    },
    "ENFP": {
        "exercise": "💃 춤추기",
        "reading": "📚 재미있는 소설",
        "extra": "🎉 새로운 활동 도전"
    },
    "ISTJ": {
        "exercise": "🚶 규칙적인 산책",
        "reading": "📚 역사/정보성 책",
        "extra": "📅 정리정돈"
    },
    "ISFJ": {
        "exercise": "🧘 가벼운 스트레칭",
        "reading": "📚 따뜻한 이야기",
        "extra": "🍵 편안한 휴식"
    },
    "ESTJ": {
        "exercise": "🏃‍♂️ 체계적인 운동",
        "reading": "📚 실용적인 자기계발서",
        "extra": "✅ 할 일 체크리스트"
    },
    "ESFJ": {
        "exercise": "🏐 단체 스포츠",
        "reading": "📚 공감형 이야기",
        "extra": "👫 친구들과 시간 보내기"
    },
    "ISTP": {
        "exercise": "🧗 클라이밍",
        "reading": "📚 실용 기술 관련 책",
        "extra": "🔧 만들기 활동"
    },
    "ISFP": {
        "exercise": "🚶 감성 산책",
        "reading": "📚 예술/사진 책",
        "extra": "🎶 음악 듣기"
    },
    "ESTP": {
        "exercise": "⚽ 스포츠 활동",
        "reading": "📚 액션/모험 이야기",
        "extra": "🎢 스릴 있는 경험"
    },
    "ESFP": {
        "exercise": "🎤 노래 & 춤",
        "reading": "📚 가벼운 재미있는 책",
        "extra": "🎉 파티나 이벤트 참여"
    }
}

# 버튼
if st.button("✨ 추천 받기"):
    data = solutions[mbti]

    # 재미 효과
    st.balloons()
    st.snow()

    st.success(f"🎉 {mbti} 유형을 위한 스트레스 해소 방법!")

    st.markdown(f"""
    ## 🧘 추천 힐링 방법

    **{data['exercise']}**

    ---

    ## 📚 추천 독서

    **{data['reading']}**

    ---

    ## 🎯 추가 힐링 활동

    **{data['extra']}**

    ---

    🌿 오늘도 수고했어요! 자신에게 맞는 방법으로 편안한 시간을 보내세요 😊
    """)

st.divider()
st.caption("💡 MBTI 기반 스트레스 해소 추천 앱 | Streamlit")
