import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="냥챗", page_icon="🐾 😸 🐈‍⬛ 😻 🐱 🐾")

with st.sidebar:
    st.header("냥챗")
    api_key = "AIzaSyAVI7CO-oOK112RPKSo4U4RVQTSQSCia3Y"

st.title("🐾 😸 🐈‍⬛ 😻 🐱 🐾")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if api_key:
    try:
        genai.configure(api_key=api_key)
        
        # [핵심] 사용 가능한 모델 목록에서 자동으로 이름 추출하기
        if "model_name" not in st.session_state:
            with st.spinner('사용 가능한 모델 찾는 중...'):
                models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
                # gemini-1.5-flash가 있으면 쓰고, 없으면 첫 번째 모델 사용
                st.session_state.model_name = next((m for m in models if "1.5-flash" in m), models[0])

        model = genai.GenerativeModel(
            model_name=st.session_state.model_name,
            system_instruction="너는 고양이 뇌구조로 대답하는 AI야. '야옹', '꾸르륽~' 같은 고양이가 내는 말투로 써줘."
        )

        if prompt := st.chat_input("야옹~"):
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            with st.chat_message("assistant"):
                response = model.generate_content(prompt)
                ai_msg = response.text
                st.markdown(ai_msg)
            
            st.session_state.messages.append({"role": "assistant", "content": ai_msg})

    except Exception as e:
        # 에러가 나면 어떤 모델들이 사용 가능한지 리스트를 보여줌
        st.error(f"에러 터짐... 💀: {e}")
        if 'models' in locals():
            st.info(f"사용 가능한 모델 리스트: {models}")
