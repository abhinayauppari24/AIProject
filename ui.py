import streamlit as st
from dotenv import load_dotenv
from graph import build_graph
from rich import print
load_dotenv()

st.set_page_config(
    page_title="AI Operations Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Operations Assistant")

st.markdown("""
This assistant:
- Plans tasks using an LLM  
- Executes real API calls (GitHub + Weather)  
- Verifies and formats the final response  
""")

# Initialize graph once
@st.cache_resource
def load_graph():
    return build_graph()

graph = load_graph()

task = st.text_area(
    "Enter your task",
    placeholder="Example: Find top Python GitHub repos and check weather in Bangalore",
    height=120
)

if st.button("Run Assistant 🚀"):
    if not task.strip():
        st.warning("Please enter a task")
    else:
        with st.spinner("Thinking..."):
            output = graph.invoke({"task": task})

        st.success("Task completed!")

        # Planner output
        with st.expander("🧠 Planner Output"):
            st.json(output['plan'])

        # Executor output
        with st.expander("⚙️ Executor Output"):
            st.json(output['result'])

        # Final Answer
        st.markdown("### ✅ Final Answer")
        st.markdown(output["final"].content)
