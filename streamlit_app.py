import streamlit as st

# 초기화
if "page" not in st.session_state:
    st.session_state.page = "start"

def go_to(page_name):
    st.session_state.page = page_name

# 시작 화면
if st.session_state.page == "start":
    st.title("토닥에 오신 걸 환영해요!")
    st.button("시작하기", on_click=lambda: go_to("로그인"))

# 로그인 화면
elif st.session_state.page == "로그인":
    st.title("로그인")
    st.text_input("아이디", key="login_id")
    st.text_input("비밀번호", type="password", key="login_pw")
    col1, col2 = st.columns(2)
    with col1:
        st.button("로그인", on_click=lambda: go_to("난이도 선택"))
    with col2:
        st.button("회원가입", on_click=lambda: go_to("회원가입"))

# 회원가입 화면
elif st.session_state.page == "회원가입":
    st.title("회원가입")
    st.text_input("아이디", key="signup_id")
    st.text_input("비밀번호", type="password", key="signup_pw")
    st.text_input("비밀번호 확인", type="password", key="signup_pw_check")
    st.button("가입 완료", on_click=lambda: go_to("난이도 선택"))

# 난이도 선택 화면
elif st.session_state.page == "난이도 선택":
    st.title("챌린지 난이도 선택")
    st.button("상", on_click=lambda: go_to("홈"))
    st.button("중", on_click=lambda: go_to("홈"))
    st.button("하", on_click=lambda: go_to("홈"))

# 홈 화면
elif st.session_state.page == "홈":
    st.title("🏠 홈 화면")
    st.markdown("🎯 오늘의 챌린지를 확인해보세요!")
    st.markdown("- 카페에서 혼자 주문해보기\n- 지하철에서 모르는 사람에게 길 물어보기\n- 선생님께 먼저 인사하기")

    st.button("일기 쓰러 가기", on_click=lambda: go_to("일기 - 달력"))
    st.button("커뮤니티로 이동", on_click=lambda: go_to("카키 뷰"))
    st.button("마이페이지", on_click=lambda: go_to("마이페이지"))

# 일기 - 달력 화면
elif st.session_state.page == "일기 - 달력":
    st.title(":calendar: 일기 - 달력")
    st.date_input("날짜 선택", key="selected_date")
    st.button("✍️ 일기 작성하기", on_click=lambda: go_to("일기 - 작성"))

# 일기 - 작성 화면
elif st.session_state.page == "일기 - 작성":
    st.title("✍️ 일기 작성")
    st.text_area("일기를 입력해주세요", height=300)
    st.button("💾 저장", on_click=lambda: go_to("홈"))

# 커뮤니티 (카키 뷰)
elif st.session_state.page == "카키 뷰":
    st.title("💬 커뮤니티 홈")
    st.markdown("**인기 게시글**\n- 인생이 복잡해요\n- 저도 그런 시기가 있었어요")
    st.markdown("**댓글 예시**\n→ '호의로부터 시작했어요'")
    st.button("🔔 알림 보기", on_click=lambda: go_to("카키 알림"))
    st.button("👤 채팅 프로필", on_click=lambda: go_to("채팅하기"))
    st.button("🏠 홈으로", on_click=lambda: go_to("홈"))

# 커뮤니티 - 알림
elif st.session_state.page == "카키 알림":
    st.title("🔔 커뮤니티 알림")
    st.markdown("- 댓글에 답글이 달렸어요!")
    st.button("⬅️ 커뮤니티 홈", on_click=lambda: go_to("카키 뷰"))

# 커뮤니티 - 채팅 프로필
elif st.session_state.page == "채팅하기":
    st.title("👤 채팅 프로필")
    st.markdown("- 회원 정보\n- 캐릭터 설정\n- 카키 등")
    st.button("⬅️ 커뮤니티 홈", on_click=lambda: go_to("카키 뷰"))

# 마이페이지
elif st.session_state.page == "마이페이지":
    st.title("⚙️ 마이페이지")
    st.markdown("- 계정 변경\n- 챌린지 통계\n- 로그아웃")
    st.button("🏠 홈으로", on_click=lambda: go_to("홈")) 