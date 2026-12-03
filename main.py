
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

import streamlit as st
import streamlit.components.v1 as components

# 페이지 기본 설정
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# 눈꽃 효과 CSS 및 애니메이션
st.markdown("""
<style>
/* 눈꽃이 화면 전체에 표시되도록 설정 */
.snowflake {
    position: fixed;
    top: -10px;
    color: #b9e8ff;
    user-select: none;
    pointer-events: none;
    z-index: 999999;
    animation-name: snowfall;
    animation-timing-function: linear;
    animation-iteration-count: infinite;
}

/* 눈이 위에서 아래로 떨어지는 애니메이션 */
@keyframes snowfall {
    0% {
        transform: translateY(-10vh) rotate(0deg);
        opacity: 0;
    }
    10% {
        opacity: 1;
    }
    90% {
        opacity: 1;
    }
    100% {
        transform: translateY(110vh) rotate(360deg);
        opacity: 0;
    }
}

/* 앱 배경 */
.stApp {
    background-color: #f4faff;
}
</style>
""", unsafe_allow_html=True)

# 눈꽃 애니메이션 표시
components.html("""
<div id="snow-container"></div>

<style>
#snow-container {
    position: fixed;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    overflow: hidden;
    z-index: 999999;
}

.snow {
    position: absolute;
    top: -30px;
    color: #b9e8ff;
    text-shadow: 0 0 8px white;
    animation: fall linear infinite;
}

@keyframes fall {
    0% {
        transform: translateY(-30px) translateX(0) rotate(0deg);
        opacity: 0;
    }
    10% {
        opacity: 1;
    }
    90% {
        opacity: 1;
    }
    100% {
        transform: translateY(110vh) translateX(40px) rotate(360deg);
        opacity: 0;
    }
}
</style>

<script>
const container = document.getElementById("snow-container");

// 눈꽃 65개 생성
for (let i = 0; i < 65; i++) {
    const snow = document.createElement("div");
    snow.className = "snow";
    snow.innerHTML = "❄";

    // 눈꽃의 위치와 크기를 무작위로 설정
    snow.style.left = Math.random() * 100 + "%";
    snow.style.fontSize = (Math.random() * 14 + 8) + "px";
    snow.style.animationDuration = (Math.random() * 8 + 5) + "s";
    snow.style.animationDelay = (Math.random() * 10) + "s";

    container.appendChild(snow);
}
</script>
""", height=0)

# 앱 제목
st.title("💗 두근두근 급식실 ❄️")
st.subheader("12월 3일 (목) 점심 메뉴")
st.write("오늘의 급식 메뉴에 하트를 눌러주세요!")

st.divider()

# 메뉴 이름과 사진 주소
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

# 메뉴별 하트 개수 초기화
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu["name"]: 0 for menu in menus
    }

# 메뉴 목록 출력
for i, menu in enumerate(menus):

    # 사진, 메뉴 이름, 하트 버튼을 가로로 배치
    col1, col2, col3 = st.columns([1, 3, 1])

    # 음식 사진
    with col1:
        st.image(menu["image"], width=75)

    # 메뉴 이름
    with col2:
        st.write("")
        st.markdown(f"**{menu['name']}**")

    # 하트 버튼
    with col3:
        if st.button(
            f"❤️ {st.session_state.hearts[menu['name']]}",
            key=f"heart_{i}",
            use_container_width=True
        ):
            st.session_state.hearts[menu["name"]] += 1
            st.rerun()

    st.divider()

# 전체 하트 개수
total_hearts = sum(st.session_state.hearts.values())

st.markdown(
    f"""
    <h3 style="text-align:center; color:#ff4b6e;">
        💗 총 하트 수 : {total_hearts}
    </h3>
    """,
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center; color:#75a9c9;'>"
    "❄️ 따뜻하고 맛있는 점심시간 보내세요! ❄️"
    "</p>",
    unsafe_allow_html=True
)
