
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
# 2. 제목과 안내 문구
# ---------------------------------------
st.title("💗 두근두근 급식실")
st.subheader("12월 3일 (목) 점심 메뉴 🍚")

st.write(
    "오늘의 급식 메뉴를 확인하고 "
    "마음에 드는 메뉴에 하트를 눌러 주세요! 💕"
)

# ---------------------------------------
# 3. 급식 메뉴와 사진 주소 설정
# ---------------------------------------
menus = [
    {
        "name": "친환경잡곡밥",
        "image": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp"
    },
    {
        "name": "꿀호떡",
        "image": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp"
    },
    {
        "name": "설렁탕",
        "image": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp"
    },
    {
        "name": "고등어무조림",
        "image": "https://greatsong.github.io/screens/meal/d/99642e7234.webp"
    },
    {
        "name": "시금치나물",
        "image": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp"
    },
    {
        "name": "미트볼데리야끼볶음",
        "image": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp"
    },
    {
        "name": "배추김치",
        "image": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
    }
]

# ---------------------------------------
# 4. 하트 개수 초기화
# ---------------------------------------
# 처음 실행할 때 모든 메뉴의 하트 개수를 0으로 설정합니다.
if "heart_counts" not in st.session_state:
    st.session_state.heart_counts = {
        menu["name"]: 0 for menu in menus
    }

# ---------------------------------------
# 5. 메뉴 목록 표시
# ---------------------------------------
st.divider()

st.markdown("### 🍴 오늘의 맛있는 메뉴")

for i, menu in enumerate(menus):

    # 사진, 메뉴 이름, 하트 버튼을 나란히 배치합니다.
    col1, col2, col3 = st.columns([1, 3, 1])

    # 왼쪽: 음식 사진
    with col1:
        st.image(
            menu["image"],
            width=75
        )

    # 가운데: 메뉴 이름
    with col2:
        st.markdown(
            f"#### {menu['name']}"
        )

    # 오른쪽: 하트 버튼
    with col3:
        if st.button(
            f"❤️ {st.session_state.heart_counts[menu['name']]}",
            key=f"heart_{i}",
            use_container_width=True
        ):
            # 버튼을 누르면 해당 메뉴의 하트 수가 1 증가합니다.
            st.session_state.heart_counts[menu["name"]] += 1

            # 변경된 하트 수를 화면에 바로 반영합니다.
            st.rerun()

    st.divider()

# ---------------------------------------
# 6. 마무리 문구
# ---------------------------------------
st.markdown(
    """
    <h3 style="text-align:center;">
        오늘도 맛있는 급식 먹고<br>
        행복한 하루 보내세요! 💕
    </h3>
    """,
    unsafe_allow_html=True
)
