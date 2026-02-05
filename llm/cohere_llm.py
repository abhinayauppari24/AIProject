from langchain_cohere import ChatCohere
from dotenv import load_dotenv
load_dotenv()

def get_llm():
    return ChatCohere(model="command-a-03-2025", temperature=0.3)

# llm = get_llm()
# print(llm.invoke("What is the capital of France?").content)