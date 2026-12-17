import random
import streamlit as st

st.set_page_config(page_title="벤치부터 발롱까지 (현실판)", page_icon="⚽", layout="centered")

POSITIONS = {
    "ST (스트라이커)": {"shooting": 62, "passing": 50, "dribbling": 56, "physical": 58, "goal_w": 1.35, "ast_w": 0.65},
    "LW/RW (윙어)": {"shooting": 56, "passing": 55, "dribbling": 63, "physical": 54, "goal_w": 1.0, "ast_w": 1.15},
    "CM (미드필더)": {"shooting": 52, "passing": 63, "dribbling": 57, "physical": 55, "goal_w": 0.65, "ast_w": 1.35},
    "CB (수비수)": {"shooting": 42, "passing": 54, "dribbling": 48, "physical": 65, "goal_w": 0.25, "ast_w": 0.35},
}

START_LEAGUES = {
    "대한민국 (K리그)": "K리그 2부 유스팀",
    "잉글랜드 (EFL)": "잉글랜드 3부 유스팀",
    "스페인 (세군다)": "스페인 2부 B팀",
    "독일 (분데스리가 2)": "독일 2부 유스팀",
    "일본 (J리그)": "J리그 2부 유스팀",
}

# 국적별 월드컵 기본 전력 보정
NATIONALITIES = {
    "🇰🇷 대한민국": 0.65,
    "🏴󠁧󠁢󠁥󠁮󠁧󠁿 잉글랜드": 0.82,
    "🇫🇷 프랑스": 0.88,
    "🇧🇷 브라질": 0.88,
    "🇦🇷 아르헨티나": 0.86,
    "🇯🇵 일본": 0.68,
}

WORLD_CUP_AGES = {18, 22, 26, 30, 34}

LIFE_CHOICES = {
    17: {
        "title": "고등학교 졸업 전, 첫 갈림길",
        "desc": "프로 구단 1군 콜업 제의와 대학 진학 제의가 동시에 왔습니다.",
        "options": [
            ("🔥 1군 직행 (하이리스크)", "reputation+8, stamina-15, shooting+2, passing+2", "벤치에서 시작하지만 1군 경험을 쌓으며 빠르게 주목받았습니다."),
            ("🎓 대학 진학 후 드래프트", "shooting+5, passing+5, physical+4, reputation-2", "기초를 탄탄히 다져 기술이 크게 성장했습니다."),
            ("✈️ 해외 유스 트라이아웃", "dribbling+6, money-50, reputation+5", "낯선 환경에서 드리블 감각을 키우며 스카우터의 눈에 띄었습니다."),
        ],
    },
    19: {
        "title": "U-20 월드컵 차출 vs 소속팀 주전 경쟁",
        "desc": "대표팀 차출 명단에 들었지만, 소속팀 감독은 남아달라고 설득합니다.",
        "options": [
            ("🌍 대표팀 차출 강행", "fans+15000, reputation+10, stamina-20", "세계 무대에서 활약하며 전국구 유망주로 떠올랐습니다!"),
            ("🏟️ 소속팀 잔류 선택", "shooting+4, physical+3, money+100", "감독의 신임을 얻어 주전 자리를 굳혔습니다."),
        ],
    },
    21: {
        "title": "국제대회 메달과 커리어의 기로",
        "desc": "유럽 진출을 앞두고 메이저 연령별 대회에서 금메달에 도전할 수 있는 기회입니다.",
        "options": [
            ("🏅 국제대회 올인", "stamina-25, physical+2, reputation+12", "혹독한 일정을 버텨내며 커리어의 큰 걸림돌을 해결했습니다!"),
            ("💼 에이전시 계약 집중", "money+250, passing+4, dribbling+3", "당장의 커리어와 계약 조건을 극대화하는 데 집중했습니다."),
        ],
    },
    24: {
        "title": "최전성기를 앞둔 빅클럽 오퍼",
        "desc": "빅리그 명문 구단과 막대한 연봉을 제시한 신흥 구단 중 선택해야 합니다.",
        "options": [
            ("🏆 빅리그 명문 도전", "reputation+15, club:빅리그 강팀, shooting+3", "꿈의 무대에 입성해 전 세계의 주목을 받습니다!"),
            ("💰 초대형 연봉 계약", "money+1500, fans+5000, reputation-3", "막대한 부를 쌓았지만 언론의 시선은 다소 차갑습니다."),
        ],
    },
    27: {
        "title": "커리어 하이 & 주장 완장 제안",
        "desc": "팀의 핵심 에이스로 자리 잡았습니다. 감독이 주장직을 제안합니다.",
        "options": [
            ("©️ 주장 완장 수락", "reputation+15, passing+4, stamina-15", "팀을 이끌며 진정한 월드클래스 리더로 평가받습니다."),
            ("⚡ 개인 기록 집중", "shooting+6, dribbling+4, fans+25000", "팀 성적보다 개인 공격포인트에 집중해 최고의 시즌을 노립니다."),
        ],
    },
    30: {
        "title": "에이징 커브의 시작",
        "desc": "예전만큼 스프린트가 빠르지 않습니다. 플레이 스타일을 바꿀 때입니다.",
        "options": [
            ("🧠 플레이메이커 전향", "passing+8, physical-4, reputation+6", "시야와 패스 능력으로 팀의 두뇌 역할을 맡기 시작했습니다."),
            ("💪 혹독한 피지컬 유지", "physical+4, stamina-25, shooting+2", "체력 소모가 크지만 여전히 위협적인 돌파력을 유지합니다."),
        ],
    },
    33: {
        "title": "은퇴 전 마지막 불꽃",
        "desc": "신체 나이가 한계에 가까워졌습니다. 마지막 시즌을 어떻게 보낼까요?",
        "options": [
            ("🏟️ 친정팀 복귀(낭만)", "fans+40000, reputation+10, club:친정팀 레전드", "홈 팬들의 뜨거운 박수 속에 아름다운 마무리를 준비합니다."),
            ("🔥 해외에서 끝까지 경쟁", "money+800, stamina-20, shooting+2", "마지막 순간까지 최고 수준 무대에 남기로 결심했습니다."),
        ],
    },
}

INJURY_CHOICE = {
    "title": "🚨 치명적인 무릎 부상 발생!",
    "desc": "체력이 바닥난 상태에서 무리하다가 큰 부상을 당했습니다. 어떻게 대처할까요?",
    "options": [
        ("🏥 수술 후 1시즌 완벽 재활", "stamina+60, money-150", "1시즌을 쉬며 치료에 전념해 건강한 몸으로 복귀할 준비를 마쳤습니다."),
        ("💉 진통제 투혼 강행군", "physical-5, dribbling-4, stamina-10, reputation+8", "투혼을 발휘해 찬사를 받았지만 몸 상태가 영구적으로 나빠졌습니다."),
    ],
}

CLUBS = [
    ("유럽 중소 리그", 45, 0.18),
    ("빅리그 중상위권", 65, 0.25),
    ("빅리그 강팀", 78, 0.35),
    ("레알 마드리드", 88, 0.45),
    ("맨체스터 시티", 88, 0.45),
    ("FC 바르셀로나", 88, 0.45),
]

def start_career(name, number, nationality, position, foot, start_country):
    p = POSITIONS[position]
    st.session_state.created = True
    st.session_state.name = name.strip() if name.strip() else "루키"
    st.session_state.number = number
    st.session_state.nationality = nationality
    st.session_state.position = position
    st.session_state.foot = foot
    st.session_state.start_country = start_country

    st.session_state.age = 17
    st.session_state.season = 1
    st.session_state.club = START_LEAGUES[start_country]

    foot_bonus = 2 if foot == "양발" else 0
    st.session_state.shooting = p["shooting"] + foot_bonus
    st.session_state.passing = p["passing"] + foot_bonus
    st.session_state.dribbling = p["dribbling"]
    st.session_state.physical = p["physical"]

    st.session_state.stamina = 100
    st.session_state.reputation = 10
    st.session_state.fans = 1000
    st.session_state.money = 50
    st.session_state.total_goals = 0
    st.session_state.total_assists = 0
    st.session_state.trophies = []
    st.session_state.last_ballon_rank = None
    st.session_state.best_ballon_rank = 999
    st.session_state.season_bonus_pts = 0
    st.session_state.pending_choice = LIFE_CHOICES.get(17)
    st.session_state.log = [
        f"{st.session_state.nationality} 출신 {st.session_state.name}(No.{number}, {position}, {foot}) 선수가 {st.session_state.club}에서 커리어를 시작했습니다!"
    ]
    st.session_state.game_over = False

def overall():
    return int(
        (st.session_state.shooting
         + st.session_state.passing
         + st.session_state.dribbling
         + st.session_state.physical) / 4
    )

def age_stage(age):
    if age <= 22:
        return "🌱 유망주 (성장기)"
    elif age <= 28:
        return "🔥 전성기 (피크)"
    else:
        return "🧠 베테랑 (관리기)"

def apply_effect(effect_str):
    for part in effect_str.split(","):
        part = part.strip()
        if part.startswith("club:"):
            st.session_state.club = part.split(":")[1]
            continue
        for op in ("+", "-"):
            if op in part:
                stat, val = part.split(op)
                val = int(val) if op == "+" else -int(val)
                if stat == "stamina":
                    st.session_state.stamina = max(10, min(100, st.session_state.stamina + val))
                elif stat in ("shooting", "passing", "dribbling", "physical"):
                    st.session_state[stat] = max(30, min(99, st.session_state[stat] + val))
                else:
                    st.session_state[stat] = max(0, st.session_state[stat] + val)
                break

def run_world_cup():
    age = st.session_state.age
    nat = st.session_state.nationality
    base_power = NATIONALITIES.get(nat, 0.7)
    my_power = overall() / 100.0
    score = base_power * 0.6 + my_power * 0.4 + random.uniform(-0.15, 0.2)

    if score >= 0.92:
        result = "🏆 월드컵 우승!"
        st.session_state.trophies.append(f"월드컵 우승({age}세)")
        st.session_state.reputation += 25
        st.session_state.fans += 100000
        st.session_state.season_bonus_pts += 35
    elif score >= 0.84:
        result = "🥈 월드컵 준우승"
        st.session_state.reputation += 15
        st.session_state.fans += 50000
        st.session_state.season_bonus_pts += 20
    elif score >= 0.76:
        result = "🥉 월드컵 4강"
        st.session_state.reputation += 10
        st.session_state.fans += 25000
        st.session_state.season_bonus_pts += 12
    elif score >= 0.66:
        result = "16강 진출"
        st.session_state.reputation += 4
        st.session_state.season_bonus_pts += 5
    else:
        result = "조별리그 탈락"

    st.session_state.log.insert(0, f"🌍 [{age}세 월드컵] {nat} 대표팀 최종 성적: {result}")

def calc_ballon_dor_rank():
    # 오버롤, 평판, 시즌 트로피 보너스를 합산해 1~50위 계산
    power = (
        overall() * 0.8
        + st.session_state.reputation * 0.6
        + st.session_state.season_bonus_pts
        + random.randint(-8, 12)
    )
    st.session_state.season_bonus_pts = 0

    if power >= 150:
        rank = 1
    elif power >= 135:
        rank = random.randint(2, 3)
    elif power >= 120:
        rank = random.randint(4, 10)
    elif power >= 100:
        rank = random.randint(11, 25)
    elif power >= 80:
        rank = random.randint(26, 40)
    else:
        rank = None  # 후보 미진입

    st.session_state.last_ballon_rank = rank
    if rank is not None:
        st.session_state.best_ballon_rank = min(st.session_state.best_ballon_rank, rank)
        if rank == 1:
            st.session_state.trophies.append(f"발롱도르({st.session_state.age}세)")
            st.session_state.log.insert(0, f"🏆 [발롱도르 1위!!] {st.session_state.name} 선수가 세계 최고의 선수로 선정되었습니다!")
        else:
            st.session_state.log.insert(0, f"📊 [발롱도르 파워랭킹] {st.session_state.age}세 시즌 최종 {rank}위!")

def get_career_grade():
    t = st.session_state.trophies
    ballon_cnt = sum(1 for x in t if "발롱도르" in x)
    wc_cnt = sum(1 for x in t if "월드컵 우승" in x)
    score = len(t) * 15 + ballon_cnt * 40 + wc_cnt * 35 + st.session_state.total_goals * 0.25 + st.session_state.reputation * 0.5

    if ballon_cnt >= 2 or (ballon_cnt >= 1 and wc_cnt >= 1):
        return "S+ 등급", "👑 불멸의 GOAT", "축구 역사에 영원히 이름이 새겨질 전설이 되었습니다."
    elif ballon_cnt >= 1 or score >= 140:
        return "S 등급", "🌟 시대의 아이콘", "전 세계 팬들이 사랑한 당대 최고의 슈퍼스타입니다."
    elif score >= 95:
        return "A 등급", "🏅 클럽 레전드", "뛰어난 커리어를 남기며 구단과 팬들의 기억에 남았습니다."
    elif score >= 60:
        return "B 등급", "⚡ 비운의 천재", "재능은 빛났지만 조금 더 높은 곳을 노릴 수 있었던 아쉬움이 남습니다."
    else:
        return "C 등급", "🧳 성실한 저니맨", "묵묵히 그라운드를 누비며 자신만의 이야기를 완성했습니다."

def advance_season():
    # 월드컵 시즌이면 먼저 대회 시뮬레이션
    if st.session_state.age in WORLD_CUP_AGES:
        run_world_cup()

    # 매년 발롱도르 파워랭킹 결산
    calc_ballon_dor_rank()

    st.session_state.age += 1
    st.session_state.season += 1
    age = st.session_state.age

    if age <= 22:
        st.session_state.stamina = min(100, st.session_state.stamina + 22)
    elif age <= 28:
        st.session_state.stamina = min(100, st.session_state.stamina + 16)
    else:
        st.session_state.stamina = min(100, st.session_state.stamina + 10)
        drop = random.randint(1, 3) if age >= 31 else random.randint(0, 2)
        st.session_state.physical = max(40, st.session_state.physical - drop)
        if drop > 0:
            st.session_state.log.insert(0, f"📉 {age}세: 노화의 영향으로 피지컬이 {drop} 하락했습니다.")

    roll = random.random()
    if roll < 0.16:
        fans_gain = random.randint(5000, 35000)
        st.session_state.fans += fans_gain
        st.session_state.reputation += 4
        st.session_state.log.insert(0, f"✨ [돌발] 하이라이트 영상이 터지며 팬이 {fans_gain:,}명 늘었습니다!")
    elif roll < 0.28:
        bonus = random.randint(150, 600)
        st.session_state.money += bonus
        st.session_state.log.insert(0, f"💰 [돌발] 광고 계약으로 {bonus}만 원을 벌었습니다!")

    if age >= 35:
        st.session_state.game_over = True
        st.session_state.pending_choice = None
        st.session_state.log.insert(0, "📣 35세의 나이로 현역에서 명예롭게 은퇴했습니다.")
    elif not st.session_state.pending_choice and age in LIFE_CHOICES:
        st.session_state.pending_choice = LIFE_CHOICES[age]

# --- 화면 렌더링 ---
st.title("⚽ 벤치부터 발롱까지 (현실판)")

if "created" not in st.session_state:
    st.subheader("🆕 선수 프로필 생성")
    st.write("커리어를 시작할 나만의 선수를 만들어보세요.")

    with st.form("player_setup"):
        col_a, col_b = st.columns(2)
        name = col_a.text_input("선수 이름", value="김민수")
        number = col_b.number_input("등번호", min_value=1, max_value=99, value=10, step=1)

        col_c, col_d = st.columns(2)
        nationality = col_c.selectbox("국적", list(NATIONALITIES.keys()))
        position = col_d.selectbox("포지션", list(POSITIONS.keys()))

        col_e, col_f = st.columns(2)
        foot = col_e.selectbox("주발", ["오른발", "왼발", "양발"])
        start_country = col_f.selectbox("시작 국가(리그)", list(START_LEAGUES.keys()))

        submitted = st.form_submit_button("🚀 커리어 시작하기", use_container_width=True)
        if submitted:
            start_career(name, int(number), nationality, position, foot, start_country)
            st.rerun()
else:
    st.markdown(
        f"**{st.session_state.name}** `#{st.session_state.number}` | "
        f"{st.session_state.nationality} | {st.session_state.position} | 주발: {st.session_state.foot}"
    )
    wc_badge = " | 🌍 **올해 월드컵 시즌!**" if st.session_state.age in WORLD_CUP_AGES and not st.session_state.game_over else ""
    st.caption(
        f"시즌 {st.session_state.season} | **{st.session_state.age}세** ({age_stage(st.session_state.age)}) | 소속: **{st.session_state.club}**{wc_badge}"
    )

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("오버롤", overall())
    c2.metric("체력", f"{st.session_state.stamina}%")
    c3.metric("평판", st.session_state.reputation)
    c4.metric(
        "발롱도르 순위",
        f"{st.session_state.last_ballon_rank}위" if st.session_state.last_ballon_rank else "후보 외",
    )

    st.progress(
        min(1.0, overall() / 99),
        text=f"슈팅 {st.session_state.shooting} | 패스 {st.session_state.passing} | 드리블 {st.session_state.dribbling} | 피지컬 {st.session_state.physical}",
    )

    st.caption(f"통산 {st.session_state.total_goals}G {st.session_state.total_assists}A | 팬: {st.session_state.fans:,}명 | 자산: {st.session_state.money:,}만 원")
    if st.session_state.trophies:
        st.success(f"획득 트로피 ({len(st.session_state.trophies)}개): {', '.join(st.session_state.trophies)}")

    st.divider()

    if st.session_state.game_over:
        grade, title, comment = get_career_grade()
        st.balloons()
        st.success(f"### 🏅 은퇴 커리어 최종 평가: [{grade}] {title}\n{comment}")
        s1, s2, s3 = st.columns(3)
        s1.metric("통산 공격포인트", f"{st.session_state.total_goals}G {st.session_state.total_assists}A")
        s2.metric("최고 발롱도르 순위", f"{st.session_state.best_ballon_rank}위" if st.session_state.best_ballon_rank < 999 else "후보 외")
        s3.metric("총 트로피", f"{len(st.session_state.trophies)}개")

        if st.button("🔄 새 선수로 다시 시작하기", use_container_width=True):
            st.session_state.clear()
            st.rerun()

    elif st.session_state.pending_choice:
        ch = st.session_state.pending_choice
        st.info(f"⚡ **[{st.session_state.age}세] {ch['title']}**\n\n{ch['desc']}")
        for idx, (label, eff, msg) in enumerate(ch["options"]):
            if st.button(label, key=f"choice_{st.session_state.age}_{idx}", use_container_width=True):
                apply_effect(eff)
                st.session_state.log.insert(0, f"🧭 [{st.session_state.age}세 선택] {label} → {msg}")
                st.session_state.pending_choice = None
                st.rerun()

    else:
        st.subheader(f"{st.session_state.age}세 시즌 행동을 선택하세요")
        b1, b2, b3, b4 = st.columns(4)

        if b1.button("🏋️ 집중 훈련", use_container_width=True):
            if st.session_state.stamina < 20:
                st.warning("체력이 부족합니다! 휴식이 필요합니다.")
            else:
                age = st.session_state.age
                gain_max = 5 if age <= 22 else (3 if age <= 28 else 2)
                st.session_state.shooting = min(99, st.session_state.shooting + random.randint(1, gain_max))
                st.session_state.passing = min(99, st.session_state.passing + random.randint(1, gain_max))
                st.session_state.dribbling = min(99, st.session_state.dribbling + random.randint(1, gain_max))
                if age <= 26:
                    st.session_state.physical = min(99, st.session_state.physical + random.randint(1, 3))
                st.session_state.stamina -= 20
                st.session_state.log.insert(0, f"{age}세: 훈련에 매진해 기량을 끌어올렸습니다.")
                advance_season()
                st.rerun()

        if b2.button("⚽ 시즌 출전", use_container_width=True):
            # 체력이 30% 미만이면 큰 부상 위험
            if st.session_state.stamina < 30 and random.random() < 0.45:
                st.session_state.pending_choice = INJURY_CHOICE
                st.session_state.log.insert(0, f"🚨 {st.session_state.age}세: 무리한 출전 끝에 큰 부상을 당했습니다!")
                st.rerun()
            else:
                age = st.session_state.age
                ovr = overall()
                p = POSITIONS[st.session_state.position]
                age_factor = 0.65 if age <= 19 else (1.0 if age <= 28 else 0.8)
                goals = max(0, int(random.gauss(ovr / 5.5, 3.5) * age_factor * p["goal_w"]))
                assists = max(0, int(random.gauss(ovr / 7.5, 2.5) * age_factor * p["ast_w"]))
                st.session_state.total_goals += goals
                st.session_state.total_assists += assists
                st.session_state.reputation += max(1, (goals + assists) // 3)
                st.session_state.fans += (goals + assists) * random.randint(800, 3000)
                st.session_state.season_bonus_pts += (goals + assists) * 0.8
                st.session_state.stamina = max(5, st.session_state.stamina - 25)
                st.session_state.log.insert(0, f"{age}세 [{st.session_state.club}]: {goals}골 {assists}도움 기록!")

                win_prob = next((c[2] for c in CLUBS if c[0] == st.session_state.club), 0.1)
                if random.random() < win_prob:
                    st.session_state.trophies.append(f"리그 우승({age}세)")
                    st.session_state.season_bonus_pts += 12
                    st.session_state.log.insert(0, "🥇 팀과 함께 리그 우승을 차지했습니다!")
                if ovr >= 82 and random.random() < 0.22:
                    st.session_state.trophies.append(f"챔피언스리그({age}세)")
                    st.session_state.reputation += 12
                    st.session_state.season_bonus_pts += 22
                    st.session_state.log.insert(0, "🏆 유럽 정상, 챔피언스리그 우승을 달성했습니다!")

                advance_season()
                st.rerun()

        if b3.button("🛌 휴식/회복", use_container_width=True):
            rec = random.randint(30, 50)
            st.session_state.stamina = min(100, st.session_state.stamina + rec)
            st.session_state.log.insert(0, f"{st.session_state.age}세: 재활과 휴식으로 체력을 {rec}% 회복했습니다.")
            advance_season()
            st.rerun()

        if b4.button("✈️ 이적 시장", use_container_width=True):
            available = [c for c in CLUBS if c[1] <= st.session_state.reputation + 15 and c[0] != st.session_state.club]
            if available:
                new_club, _, _ = random.choice(available)
                st.session_state.club = new_club
                st.session_state.reputation += 5
                st.session_state.log.insert(0, f"{st.session_state.age}세: '{new_club}'(으)로 이적했습니다!")
            else:
                st.session_state.log.insert(0, f"{st.session_state.age}세: 아직 매력적인 오퍼가 오지 않았습니다.")
            advance_season()
            st.rerun()

    st.divider()
    st.subheader("📜 커리어 연대기")
    for entry in st.session_state.log[:12]:
        st.write(f"- {entry}")
