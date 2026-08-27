import os, time, threading, uvicorn, nest_asyncio
from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langserve import add_routes
from langchain_groq import ChatGroq

os.environ["GROQ_API_KEY"] = "keyy"
app = FastAPI(title="LangServe Demo")
llm = ChatGroq(model="openai/gpt-oss-120b")

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert LangChain/LangServe teacher."),
    ("user", "{question}")
])
chain = prompt | llm | StrOutputParser()
add_routes(app, chain, path="/chat")

nest_asyncio.apply()
def run_server():
    uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=8000)).run()

threading.Thread(target=run_server, daemon=True).start()
time.sleep(3)
print("Server running at http://127.0.0.1:8000")

import requests
from IPython.display import Markdown, display

r = requests.post(
    "http://127.0.0.1:8000/chat/invoke",
    json={"input": {"question": "What is LangServe?"}}
)
display(Markdown(r.json()["output"]))
