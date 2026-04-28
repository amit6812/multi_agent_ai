# from requests import request
# import streamlit as st
# import requests



# # Page config   
# st.set_page_config(
#     page_title='AI Research Hub',
#     layout = 'wide')


# st.title('Enterprise AI Agent Dashboard')
# st.write('FastApi Backend  +  Groq + CrewAI')

# topic = st.text_input('Write the topic')

# if st.button('Run Research'):
#     if topic:
#         with st.spinner('FastApi is proccessing through Groq LPU..'):
#             response = requests.post(
#                 "http://localhost:8000/research",
#                 json = {'topic':topic}
#             )

#             if response.status_code ==200:
#                 result = response.json()
#                 st.success('Done')
#                 st.markdown(result['output'])
#             else:
#                 st.error("Backend Error!")

import streamlit as st
import requests

# Page config   
st.set_page_config(
    page_title='AI Research Hub',
    layout='wide'
)

# ---------- MODERN UI CSS ----------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: white;
}

h1 {
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #cbd5f5;
    margin-bottom: 30px;
}

.block-container {
    padding-top: 2rem;
}

.card {
    background: rgba(255, 255, 255, 0.05);
    padding: 25px;
    border-radius: 15px;
    backdrop-filter: blur(10px);
    box-shadow: 0px 0px 20px rgba(0,0,0,0.3);
}

.stButton>button {
    width: 100%;
    height: 50px;
    border-radius: 10px;
    font-size: 16px;
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white;
}

.stTextInput>div>div>input {
    border-radius: 10px;
    padding: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.title('🤖 Enterprise AI Agent Dashboard')
st.markdown('<div class="subtitle">FastAPI + Groq + CrewAI Powered Research System</div>', unsafe_allow_html=True)

# ---------- LAYOUT ----------
col1, col2 = st.columns([1, 2])

# ---------- INPUT PANEL ----------
with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    
    st.subheader("🔍 Enter Topic")
    topic = st.text_input('Write the topic')
    
    run = st.button('🚀 Run Research')
    
    st.markdown('</div>', unsafe_allow_html=True)

# ---------- OUTPUT PANEL ----------
with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    
    st.subheader("📊 Output")
    
    if run:
        if topic:
            with st.spinner('⚡ AI Agents working via Groq...'):
                try:
                    response = requests.post(
                        "http://localhost:8000/research",
                        json={'topic': topic}
                    )

                    if response.status_code == 200:
                        result = response.json()
                        st.success('✅ Research Completed')

                        st.markdown("---")
                        st.markdown(result['output'])

                    else:
                        st.error(f"❌ Backend Error: {response.status_code}")

                except Exception as e:
                    st.error(f"⚠️ Connection Error: {e}")

        else:
            st.warning("⚠️ Please enter a topic")

    st.markdown('</div>', unsafe_allow_html=True)