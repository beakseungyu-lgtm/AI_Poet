#pip install python-dotenv
#pip install langchain-openai
#pip install streamlit

#from dotenv import load_dotenv
#load_dotenv()

from langchain_openai import ChatOpenAI("model="gpt-4o-mini")
chat_model = ChatOpenAI("model="gpt-4o-mini")

subject="AI"
result=chat_model.invoke(subject+"에 대한 시를 써줘")
print(result.content)

import streamlit as st

st.title("시 쓰는 아이")
subject=st.text_input("주제를 입력하세요.")
st.write("시의 주제:" + subject)

if st.button("시 쓰기"):
    with st.spinner("작성중"):
        result=chat_model.invoke(subject + "에 대한 시를 써줘")
        st.write(result.content)
