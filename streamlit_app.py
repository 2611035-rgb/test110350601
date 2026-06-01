import streamlit as st

# 1. 페이지 설정 (웹 브라우저 탭에 표시될 내용)
st.set_page_config(
    page_title="나의 멋진 자기소개",
    page_icon="👋",
    layout="centered"
)

# 2. 헤더 섹션
st.title("안녕하세요! 저를 소개합니다. 👋")
st.subheader("열정적인 성장형 개발자, 홍길동입니다.")

# 구분선
st.markdown("---")

# 3. 본문 섹션 (레이아웃 나누기)
col1, col2 = st.columns([1, 2])

with col1:
    # 프로필 이미지 (이미지 파일이 있다면 'profile.jpg' 경로 입력, 없으면 이모지로 대체 가능)
    # st.image("profile.jpg", width=200)
    st.markdown("### 👤 Profile")
    st.write("**이름:** 홍길동")
    st.write("**역할:** 백엔드 / 데이터 엔지니어")
    st.write("**지역:** 서울, 대한민국")

with col2:
    st.markdown("### 📝 소개")
    st.write(
        "문제를 해결하고 효율적인 시스템을 구축하는 것에 매력을 느낍니다. "
        "새로운 기술을 배우는 것을 두려워하지 않으며, 팀원들과의 원활한 소통을 중요하게 생각합니다."
    )
    
    # 기술 스택을 배지 형태로 표현
    st.markdown("### 🛠 Tech Stacks")
    st.caption("Python | Streamlit | Django | SQL | Git")

st.markdown("---")

# 4. 프로젝트 / 경력 섹션 (접고 펼칠 수 있는 Expanders 사용)
st.markdown("### 🚀 주요 프로젝트")

with st.expander("📂 프로젝트 1: 스트림릿을 활용한 대시보드 구축"):
    st.write("- **설명:** 공공 데이터를 활용해 사용자가 보기 편한 시각화 웹 사이트 제작")
    st.write("- **성과:** 기존 엑셀 작업 대비 데이터 분석 속도 50% 향상")

with st.expander("📂 프로젝트 2: AI 기반 챗봇 서비스"):
    st.write("- **설명:** LLM API를 연동하여 고객 응대 자동화 챗봇 개발")
    st.write("- **성과:** 일일 문의 처리량 30% 증가")

st.markdown("---")

# 5. 인터랙티브 기능 (방명록 또는 응원 메시지 받기)
st.markdown("### 💬 응원 한마디 남기기")
visitor_name = st.text_input("성함이나 닉네임을 적어주세요:")
message = st.text_area("메시지:")

if st.button("메시지 보내기"):
    if visitor_name and message:
        st.success(f"🎉 {visitor_name}님의 소중한 메시지가 전송되었습니다! 감사합니다.")
        # 실제 데이터베이스나 파일에 저장하는 로직을 추가할 수도 있습니다.
    else:
        st.warning("이름과 메시지를 모두 입력해주세요!")

# 6. 푸터 (연락처 정보)
st.markdown("---")
st.markdown(
    "<center>📧 Email: gil-dong@email.com | 💻 GitHub: github.com/gildong</center>", 
    unsafe_allow_html=True
)