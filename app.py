import os 
from dotenv import load_dotenv 
from langchain.chat_models import init_chat_model 
from langchain.messages import HumanMessage, SystemMessage

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

system_msg = SystemMessage("You are a Python tutor who explains concepts with simple code examples.")
human_msg = HumanMessage("Explain what a dictionary is in Python with an example.")
messages = [system_msg, human_msg]

model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    api_key=GROQ_API_KEY
)

response = model.invoke(messages)
print(response.content)