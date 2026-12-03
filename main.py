import streamlit as st

# ---------------------------------------
# 1. 페이지 기본 설정
# ---------------------------------------
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="❤️",
    layout="centered"
)

# ---------------------------------------
# 2. 급식 메뉴 설정
# ---------------------------------------
st.title("💗 두근두근 급식실")
st.subheader("12월 3일 (목) 점심 메뉴 🍚")

st.write("오늘의 급식 메뉴를 확인하고 마음에 드는 메뉴에 하트를 눌러 주세요!")

menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# ---------------------------------------
# 3. 하트 개수 초기화
# ---------------------------------------
# 처음 실행할 때 메뉴별 하트 개수를 0으로 설정합니다.
if "heart_counts" not in st.session_state:
    st.session_state.heart_counts = {
        menu: 0 for menu in menus
    }

# ---------------------------------------
# 4. 메뉴와 하트 버튼 표시
# ---------------------------------------
st.divider()

st.markdown("### 🍴 오늘의 맛있는 메뉴")

for i, menu in enumerate(menus):

    # 메뉴와 하트 버튼을 같은 줄에 배치합니다.
    col1, col2 = st.columns([4, 1])

    with col1:
        st.markdown(f"#### {menu}")

    with col2:
        # 버튼을 누르면 해당 메뉴의 하트 수가 1 증가합니다.
        if st.button(
            f"❤️ {st.session_state.heart_counts[menu]}",
            key=f"heart_{i}",
            use_container_width=True
        ):
            st.session_state.heart_counts[menu] += 1
            st.rerun()

    st.divider()

# ---------------------------------------
# 5. 마무리 문구
# ---------------------------------------
st.markdown(
    "<h3 style='text-align:center;'>"
    "오늘도 맛있는 급식 먹고 행복한 하루 보내세요! 💕"
    "</h3>",
    unsafe_allow_html=True
)
