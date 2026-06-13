import streamlit as st
import random
import time

# 1. 시스템 설정
st.set_page_config(page_title="결정 장애 해결기", layout="centered")
st.title("🧠 결정 장애 해결기")
st.caption("말 앞뒤 안 맞는 버그 수정 완료! 더 똑똑하고 매콤해졌습니다.")

# 2. 초경량 데이터베이스 (잘림 방지 수직 배치)
scores = {}
scores['롤'] = 5
scores['옵치'] = 5
scores['오버워치'] = 5
scores['배그'] = 5
scores['발로'] = 5
scores['게임'] = 5
scores['마라탕'] = 3
scores['치킨'] = 3
scores['피자'] = 3
scores['삼겹살'] = 4
scores['엽떡'] = 3
scores['야식'] = 2
scores['술'] = 3
scores['과제'] = 10
scores['공부'] = 9
scores['운동'] = 9
scores['청소'] = 8
scores['독서'] = 8
scores['부모'] = 10
scores['휴강'] = 1
scores['학점'] = 1
scores['도박'] = 1

pos_hints = ['좋은', '추천', '행복', '성공', '도움', '발전', '건강']
neg_hints = ['귀찮', '피곤', '포기', '놀까', '지름', '충동', '땡땡']

# 3. 화면 탭 구성
tab1, tab2, tab3 = st.tabs([
    "💬 할까 말까? (단일 결정)", 
    "⚖️ 대안 중 고르기 (선택형)", 
    "🎡 복불복 뽑기 (룰렛)"
])

# 4. 탭 1: 단일 결정 (오류 수정본)
with tab1:
    st.markdown("### 🎯 하나의 행동을 할까 말까 고민될 때")
    user_query = st.text_input(label="질문을 입력하세요:", value="오늘 롤 한판 할까 말까?", key="single_input")
    
    if st.button("단답형 판단 받기", key="b1", type="primary"):
        if not user_query.strip():
            st.warning("질문을 입력해 주세요!")
        else:
            score = 5
            found = False
            for k in scores.keys():
                if k in user_query:
                    score = scores[k]
                    found = True
                    break
            if not found:
                p = sum(1 for h in pos_hints if h in user_query)
                n = sum(1 for h in neg_hints if h in user_query)
                if p > n:
                    score = 7
                elif n > p:
                    score = 3

            # 말 앞뒤가 완벽하게 맞도록 멘트 구조 수정
            if score > 5:
                res = "당장 하세요! (강력 추천)"
                m1 = random.choice(["갓생", "성공", "미래", "성장"])
                m2 = random.choice(["치트키", "정답", "지름길", "최선"])
                reason = f"이것은 {m1}의 길로 가는 최고의 {m2}입니다. 망설이지 마세요!"
            elif score < 5:
                res = "절대 하지 마세요! (비추천)"
                m1 = random.choice(["파멸", "후회", "지옥", "폭망"])
                m2 = random.choice(["도파민", "귀찮음", "유혹", "뇌절"])
                reason = f"순간의 {m2}에 속지 마세요. 결국 {m1}의 지름길이 될 뿐입니다."
            else:
                res = random.choice(["하는 것을 추천합니다.", "하지 않는 것을 추천합니다."])
                m1 = random.choice(["소소한", "평범한", "무난한"])
                if "않는 것을" in res:
                    reason = f"인생에 큰 이득 없는 {m1} 행동입니다. 차라리 쉬는 걸 추천합니다."
                else:
                    reason = f"가벼운 마음으로 즐길 수 있는 {m1} 행동이니 그냥 편하게 하세요."
            
            st.success(f"🤖 시스템 판단: {res}")
            st.info(f"💡 시스템의 팩트 폭행: \n{reason}")

# 5. 탭 2: 여러 대안 중 고르기 (랜덤 멘트 다채로움 추가)
with tab2:
    st.markdown("### ⚖️ 여러 선택지 중 상식적으로 가장 좋은 것 고르기")
    user_options = st.text_input(label="대안들을 쉼표(,)로 구분해서 입력하세요:", value="롤 하기, 미뤄둔 과제하기, 마라탕 먹기", key="compare_input")
    
    if st.button("가장 좋은 것 고르기", key="b2", type="primary"):
        if not user_options.strip():
            st.warning("선택지를 입력해 주세요!")
        else:
            options = [o.strip() for o in user_options.split(",") if o.strip()]
            if len(options) < 2:
                st.warning("비교할 대안을 최소 2개 이상 입력해 주세요!")
            else:
                best_option = options[0]
                max_score = -1
                
                for opt in options:
                    current_score = 5
                    for k in scores.keys():
                        if k in opt:
                            current_score = scores[k]
                            break
                    if current_score == 5:
                        p = sum(1 for h in pos_hints if h in opt)
                        n = sum(1 for h in neg_hints if h in opt)
                        if p > n:
                            current_score = 7
                        elif n > p:
                            current_score = 3
                    if current_score > max_score:
                        max_score = current_score
                        best_option = opt
                
                # 선택형 결과 멘트도 단어 조각 조합으로 다채롭게 변경!
                if max_score > 5:
                    m1 = random.choice(["생산적인", "훌륭한", "갓생용"])
                    m2 = random.choice(["치트키", "최선의 선택", "정답"])
                    reason = f"제시된 대안 중 가장 {m1} 성향을 띤 최고의 {m2}입니다."
                elif max_score < 5:
                    m1 = random.choice(["유혹적인", "자극적인", "위험한"])
                    m2 = random.choice(["차악", "최후의 보루", "탈출구"])
                    reason = f"다들 상태가 영... 그나마 리스크가 가장 적은 {m1} 행동 중의 {m2}입니다."
                else:
                    m1 = random.choice(["도긴개긴한", "평범한", "비슷비슷한"])
                    m2 = random.choice(["기분", "직감", "끌림"])
                    reason = f"전부 {m1} 선택지들입니다. 고민하지 말고 본인의 {m2}대로 가세요."
                
                st.success(f"🤖 시스템 상식 추천: **[{best_option}]**")
                st.info(f"💡 선정 이유: \n{reason} (상식 생산성 지수: {max_score}점)")

# 6. 탭 3: 디지털 룰렛
with tab3:
    st.subheader("🎡 돌려라! 디지털 룰렛")
    user_inputs = st.text_input("선택지 (쉼표 구분):", value="롤, 오버워치, 배그, 마라탕, 치킨", key="r_text")
    
    if st.button("룰렛 돌리기!!", key="b3", type="primary"):
        if not user_inputs.strip():
            st.warning("선택지를 입력해 주세요!")
        else:
            items = [item.strip() for item in user_inputs.split(",") if item.strip()]
            if len(items) < 2:
                st.warning("최소 2개 이상 입력해 주세요!")
            else:
                status_text = st.empty()
                for _ in range(15):
                    temp_pick = random.choice(items)
                    status_text.markdown(f"### 🎡 룰렛 회전 중... ➡️ **[ {temp_pick} ]**")
                    time.sleep(0.08)
                
                picked = random.choice(items)
                status_text.empty()
                st.balloons()
                st.success(f"🎯 룰렛의 최종 선택: **[{picked}]**")
