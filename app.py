import streamlit as st
import time

st.set_page_config(page_title="독서실 운영 시뮬레이션", page_icon="📚", layout="centered")
st.title(" 📚 독서실 알바생의 하루: 이용자 만족도 관리")
st.caption("독서실 이용자들의 만족도를 높이고 무사히 퇴근하세요!")

st.subheader("학번: 2025404010 | 이름: 정유후") 


@st.cache_data
def load_scenarios():
    return [
        {"id": 1, "situation": "1인실에서 코를 골며 자는 학생 발견. 다른 이용자들의 항의가 들어오고 있습니다.", 
         "choices": {"A": {"text": "조심스럽게 깨워 주의를 준다.", "stress": 20, "trust": 30}, 
                     "B": {"text": "항의한 사람에게 조금만 참아달라고 한다.", "stress": 10, "trust": -30}}},
        {"id": 2, "situation": "분리수거함이 꽉 찼습니다. 이용자들이 쓰레기를 버리지 못해 데스크 주변을 서성입니다.", 
         "choices": {"A": {"text": "즉시 나가서 라벨까지 깔끔하게 정리한다.", "stress": 30, "trust": 40}, 
                     "B": {"text": "마감 때 한꺼번에 하겠다고 안내한다.", "stress": -10, "trust": -40}}},
        {"id": 3, "situation": "화장실이 더러워졌습니다. 더러운 화장실을 보고 이용자가 표정을 찡그립니다.", 
         "choices": {"A": {"text": "바로 꼼꼼하고 깨끗하게 청소한다.", "stress": 25, "trust": 30}, 
                     "B": {"text": "대충 청소하고 다음날 다시 하기로 한다", "stress": 15, "trust": -20}}}
    ]


if 'logged_in' not in st.session_state: st.session_state.logged_in = False
if 'stress_level' not in st.session_state: st.session_state.stress_level = 0
if 'user_trust' not in st.session_state: st.session_state.user_trust = 50
if 'step' not in st.session_state: st.session_state.step = 0

if not st.session_state.logged_in:
    st.markdown("### 🔒 알바생 출근부")
    with st.form("login_form"):
        username = st.text_input("알바생 이름")
        password = st.text_input("출근 코드 ", type="password")
        if st.form_submit_button("출근하기"):
            if username and password == "0519":
                st.session_state.logged_in = True
                st.session_state.user_name = username
                st.rerun()
            else: st.error("정보를 올바르게 입력하세요.")
else:
    scenarios = load_scenarios()
    
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="🤯 나의 스트레스", value=f"{st.session_state.stress_level}%")
    with col2:
        st.metric(label="👥 이용자 만족도", value=f"{st.session_state.user_trust}%")
    st.divider()

    if st.session_state.step < len(scenarios):
        current = scenarios[st.session_state.step]
        st.info(f"📍 상황 {st.session_state.step + 1}: {current['situation']}")
        
        for key, value in current['choices'].items():
            if st.button(value['text'], key=f"{key}_{st.session_state.step}", use_container_width=True):
                st.session_state.stress_level += value['stress']
                st.session_state.user_trust += value['trust']
                st.session_state.step += 1
                st.rerun()
    else:
        st.balloons()
        st.header("🏁 일과 종료: 이용자 평가")
        
    
        if st.session_state.user_trust >= 80:
            st.success(f"🏆 **최고의 독서실!** 이용자 만족도가 좋아보입니다. 퇴근길이 가볍네요.")
        elif st.session_state.user_trust >= 40:
            st.warning(f"⚖️ **무난한 하루.** 큰 불만은 없었지만, 몇몇 이용자들이 만족스럽지 않아 보입니다.")
        else:
            st.error(f"📉 **만족도 하락** 환불 요청이 들어오고 이용자들이 떠나갑니다. 내일은 각오해야겠어요.")
        
        if st.button("내일 다시 출근하기"):
            st.session_state.step = 0
            st.session_state.stress_level = 0
            st.session_state.user_trust = 50
            st.rerun()