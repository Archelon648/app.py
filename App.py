import streamlit as st
import pandas as pd

# 1. 페이지 기본 설정
st.set_page_config(
    page_title="인터랙티브 바다생물 도감",
    page_icon="🌊",
    layout="wide"
)

# 2. 완성된 바다생물 8종 데이터
INITIAL_CREATURES = [
    {
        "emoji": "🦈",
        "name": "쿠키커터상어",
        "scientific_name": "Isistius brasiliensis",
        "habitat": "심해",
        "depth_min": 85,
        "depth_max": 3500,
        "max_size_cm": 56,
        "bioluminescence": True,
        "danger_level": "보통",
        "summary": "몸집은 작지만 둥글고 날카로운 이빨로 고래, 참치, 심지어 잠수함의 고무 외피까지 쿠키 틀처럼 동그랗게 파먹는 기생형 심해 상어입니다.",
        "fun_fact": "배 부분에 발광 기관이 있어 아래에서 올려다보면 빛과 섞여 보이지 않게 위장(역음영)하며, 목 부분의 어두운 띠만 남겨 작은 물고기처럼 보이게 해 대형 포식자를 유인합니다."
    },
    {
        "emoji": "🐙",
        "name": "푸른고리문어",
        "scientific_name": "Hapalochlaena lunulata",
        "habitat": "산호초",
        "depth_min": 0,
        "depth_max": 50,
        "max_size_cm": 20,
        "bioluminescence": False,
        "danger_level": "높음",
        "summary": "골프공만 한 작은 크기지만 복어 독으로 유명한 테트로도톡신(TTX)을 지니고 있어 지구상에서 가장 치명적인 해양생물 중 하나입니다.",
        "fun_fact": "평소에는 모래나 바위 색과 비슷한 갈색이지만, 위협을 느끼면 0.3초 만에 선명한 형광 파란색 고리 무늬를 띄워 경고합니다."
    },
    {
        "emoji": "🦑",
        "name": "대왕오징어",
        "scientific_name": "Architeuthis dux",
        "habitat": "심해",
        "depth_min": 300,
        "depth_max": 1000,
        "max_size_cm": 1300,
        "bioluminescence": False,
        "danger_level": "보통",
        "summary": "전설 속 괴물 '크라켄'의 모델로 알려진 초대형 두족류입니다. 어두운 심해에서 향유고래와 치열한 생존 경쟁을 벌입니다.",
        "fun_fact": "눈 지름이 약 25~30cm로 축구공만 하며, 이는 지구상에 존재하는 모든 동물 중 가장 큰 눈입니다. 덕분에 빛이 거의 없는 심해에서도 포식자의 움직임을 감지합니다."
    },
    {
        "emoji": "🐋",
        "name": "흰수염고래",
        "scientific_name": "Balaenoptera musculus",
        "habitat": "외양",
        "depth_min": 0,
        "depth_max": 500,
        "max_size_cm": 3000,
        "bioluminescence": False,
        "danger_level": "낮음",
        "summary": "지구 역사상 존재했던 모든 동물을 통틀어 가장 거대한 생물입니다. 거대한 덩치와 달리 주로 아주 작은 크릴새우를 걸러 먹습니다.",
        "fun_fact": "심장 무게만 경차 한 대와 비슷한 약 600kg에 달하며, 울음소리는 최대 188데시벨로 수백 km 떨어진 바다에서도 들릴 정도입니다."
    },
    {
        "emoji": "🐟",
        "name": "초롱아귀",
        "scientific_name": "Himantolophus groenlandicus",
        "habitat": "심해",
        "depth_min": 200,
        "depth_max": 2000,
        "max_size_cm": 60,
        "bioluminescence": True,
        "danger_level": "낮음",
        "summary": "이마에 달린 발광 기관(에스카)으로 빛을 내어 먹이를 유인하는 대표적인 심해어입니다. 우리가 아는 모습은 대부분 암컷입니다.",
        "fun_fact": "수컷은 암컷보다 수십 배 작게 태어나며, 짝을 찾으면 암컷의 몸에 달라붙어 혈관을 공유하며 일생을 함께하는 독특한 번식 방식을 가집니다."
    },
    {
        "emoji": "🦄",
        "name": "일각고래",
        "scientific_name": "Monodon monoceros",
        "habitat": "극지방",
        "depth_min": 0,
        "depth_max": 1500,
        "max_size_cm": 500,
        "bioluminescence": False,
        "danger_level": "낮음",
        "summary": "북극해의 차가운 얼음 바다에 서식하며, 수컷의 머리에 최대 3m까지 자라는 나선형 엄니 때문에 '바다의 유니콘'이라 불립니다.",
        "fun_fact": "뿔처럼 보이는 구조는 사실 왼쪽 윗송곳니가 변형된 것으로, 내부에 수백만 개의 신경 말단이 있어 바닷물의 염분과 수온 변화를 감지하는 센서 역할을 합니다."
    },
    {
        "emoji": "🐠",
        "name": "황제엔젤피시",
        "scientific_name": "Pomacanthus imperator",
        "habitat": "산호초",
        "depth_min": 1,
        "depth_max": 100,
        "max_size_cm": 40,
        "bioluminescence": False,
        "danger_level": "낮음",
        "summary": "인도-태평양 산호초 지대에 서식하는 화려한 열대어로, 파란색과 노란색의 선명한 줄무늬가 특징입니다.",
        "fun_fact": "어릴 때는 짙은 남색 바탕에 하얀 동심원 무늬를 띠다가 성어가 되면서 완전히 다른 줄무늬로 변신하기 때문에, 과거에는 서로 다른 종으로 오해받기도 했습니다."
    },
    {
        "emoji": "🐙",
        "name": "덤보문어",
        "scientific_name": "Grimpoteuthis",
        "habitat": "심해",
        "depth_min": 1000,
        "depth_max": 4000,
        "max_size_cm": 30,
        "bioluminescence": False,
        "danger_level": "낮음",
        "summary": "머리 양옆에 코끼리 귀처럼 생긴 지느러미가 달려 있어 디즈니 캐릭터 '덤보'에서 이름을 따온 귀여운 초심해 문어입니다.",
        "fun_fact": "포식자가 거의 없는 아주 깊은 바다에 살기 때문에 일반 문어와 달리 먹물 주머니가 없으며, 지느러미를 펄럭이며 우아하게 헤엄칩니다."
    }
]

# 세션 상태 초기화
if "creatures" not in st.session_state:
    st.session_state.creatures = INITIAL_CREATURES.copy()

creatures = st.session_state.creatures

# ==========================================
# 3. 사이드바: 검색 및 필터링 UI
# ==========================================
st.sidebar.title("🔍 도감 필터")

search_query = st.sidebar.text_input("생물 이름 / 학명 검색", placeholder="예: 상어, 문어, 고래...")

all_habitats = sorted(list(set(c["habitat"] for c in creatures)))
selected_habitats = st.sidebar.multiselect(
    "서식지 선택",
    options=all_habitats,
    default=all_habitats
)

max_possible_depth = max([c["depth_max"] for c in creatures] + [1000])
depth_range = st.sidebar.slider(
    "서식 수심 범위 (m)",
    min_value=0,
    max_value=max_possible_depth,
    value=(0, max_possible_depth),
    step=50
)

only_glow = st.sidebar.checkbox("✨ 자가 발광(Bioluminescence) 생물만 보기")

# 필터링 로직
filtered_creatures = []
for c in creatures:
    match_query = (
        search_query.lower() in c["name"].lower()
        or search_query.lower() in c["scientific_name"].lower()
    )
    match_habitat = c["habitat"] in selected_habitats
    match_depth = (c["depth_min"] <= depth_range[1]) and (c["depth_max"] >= depth_range[0])
    match_glow = (not only_glow) or c["bioluminescence"]

    if match_query and match_habitat and match_depth and match_glow:
        filtered_creatures.append(c)

# ==========================================
# 4. 메인 화면: 헤더 & 탭 구성
# ==========================================
st.title("🌊 인터랙티브 바다생물 도감")
st.caption("수심과 서식지별로 다양한 해양생물을 탐색하고, 스펙을 비교해 보세요.")

tab1, tab2, tab3 = st.tabs(["📖 도감 탐색", "⚖️ 생물 스펙 비교", "➕ 새 생물 등록"])

# --- 탭 1: 도감 탐색 ---
with tab1:
    st.subheader(f"검색 결과: 총 {len(filtered_creatures)}종")

    if not filtered_creatures:
        st.warning("조건에 맞는 바다생물이 없습니다. 왼쪽 필터를 조정해 보세요.")
    else:
        cols = st.columns(2)
        for idx, creature in enumerate(filtered_creatures):
            with cols[idx % 2]:
                with st.container(border=True):
                    st.markdown(f"### {creature.get('emoji', '🐠')} {creature['name']}")
                    st.caption(f"*{creature['scientific_name']}* | 서식지: **{creature['habitat']}**")

                    m1, m2, m3 = st.columns(3)
                    m1.metric("서식 수심", f"{creature['depth_min']}~{creature['depth_max']}m")
                    m2.metric("최대 크기", f"{creature['max_size_cm']}cm")
                    m3.metric("위험도", creature["danger_level"])

                    st.write(creature["summary"])

                    with st.expander("💡 흥미로운 TMI 보기"):
                        glow_text = "가능 ✨" if creature["bioluminescence"] else "불가능"
                        st.write(f"**자가 발광 여부:** {glow_text}")
                        st.write(creature["fun_fact"])

# --- 탭 2: 생물 스펙 비교 ---
with tab2:
    st.subheader("⚖️ 두 생물 나란히 비교하기")

    if len(creatures) < 2:
        st.info("비교하려면 최소 2종 이상의 생물이 필요합니다.")
    else:
        names = [c["name"] for c in creatures]
        col_sel1, col_sel2 = st.columns(2)
        with col_sel1:
            choice1 = st.selectbox("첫 번째 생물", names, index=0)
        with col_sel2:
            choice2 = st.selectbox("두 번째 생물", names, index=1)

        c1 = next(c for c in creatures if c["name"] == choice1)
        c2 = next(c for c in creatures if c["name"] == choice2)

        compare_df = pd.DataFrame({
            "항목": ["학명", "서식지", "최대 서식 수심 (m)", "최대 크기 (cm)", "자가 발광", "위험도"],
            c1["name"]: [
                c1["scientific_name"], c1["habitat"], c1["depth_max"],
                c1["max_size_cm"], "O" if c1["bioluminescence"] else "X", c1["danger_level"]
            ],
            c2["name"]: [
                c2["scientific_name"], c2["habitat"], c2["depth_max"],
                c2["max_size_cm"], "O" if c2["bioluminescence"] else "X", c2["danger_level"]
            ]
        })
        st.table(compare_df)

        chart_col1, chart_col2 = st.columns(2)
        with chart_col1:
            st.markdown("**최대 크기 비교 (cm)**")
            size_df = pd.DataFrame(
                {"최대 크기(cm)": [c1["max_size_cm"], c2["max_size_cm"]]},
                index=[c1["name"], c2["name"]]
            )
            st.bar_chart(size_df)

        with chart_col2:
            st.markdown("**최대 서식 수심 비교 (m)**")
            depth_df = pd.DataFrame(
                {"최대 수심(m)": [c1["depth_max"], c2["depth_max"]]},
                index=[c1["name"], c2["name"]]
            )
            st.bar_chart(depth_df)

# --- 탭 3: 새 생물 등록 ---
with tab3:
    st.subheader("➕ 나만의 바다생물 도감에 추가하기")
    st.write("새로운 생물을 입력하면 도감 탭과 비교 탭에 즉시 반영됩니다.")

    with st.form("add_creature_form", clear_on_submit=True):
        new_name = st.text_input("생물 이름*")
        new_sci = st.text_input("학명", placeholder="예: Carcharodon carcharias")
        new_habitat = st.selectbox("서식지", ["산호초", "심해", "연안", "외양", "극지방", "기타"])

        c_d1, c_d2, c_sz = st.columns(3)
        with c_d1:
            new_dmin = st.number_input("최소 수심 (m)", min_value=0, value=0)
        with c_d2:
            new_dmax = st.number_input("최대 수심 (m)", min_value=1, value=100)
        with c_sz:
            new_size = st.number_input("최대 크기 (cm)", min_value=1, value=50)

        new_danger = st.select_slider("위험도", options=["낮음", "보통", "높음"], value="낮음")
        new_glow = st.checkbox("자가 발광 가능")
        new_summary = st.text_area("특징 요약*")
        new_fact = st.text_area("흥미로운 TMI")

        submitted = st.form_submit_button("도감에 등록하기")
        if submitted:
            if not new_name or not new_summary:
                st.error("생물 이름과 특징 요약은 필수 입력 항목입니다.")
            else:
                st.session_state.creatures.append({
                    "emoji": "🌊",
                    "name": new_name,
                    "scientific_name": new_sci if new_sci else "미상",
                    "habitat": new_habitat,
                    "depth_min": int(new_dmin),
                    "depth_max": int(new_dmax),
                    "max_size_cm": int(new_size),
                    "bioluminescence": new_glow,
                    "danger_level": new_danger,
                    "summary": new_summary,
                    "fun_fact": new_fact if new_fact else "등록된 TMI가 없습니다."
                })
                st.success(f"'{new_name}'이(가) 도감에 추가되었습니다! [도감 탐색] 탭에서 확인해 보세요.")
