# 🤖 AI Operations Assistant

An agent-based AI assistant built using **LangChain**, **LangGraph**, and **Cohere**.  
It plans tasks, executes real APIs (GitHub & Weather), and verifies results.  
Includes a **Streamlit UI**.

---

## 📦 Setup

### 1. Create virtual environment

```
python -m venv .venv
source .venv/bin/activate        # macOS/Linux
.venv\Scripts\activate           # Windows
```

---

### 2. Install dependencies

```
pip install -r requirements.txt
```

---

### 🔐 Environment Variables

Create a .env file in the project root:

```
COHERE_API_KEY=your_cohere_api_key
GITHUB_TOKEN=your_github_token
OPENWEATHER_API_KEY=your_openweather_api_key
```

---

### Run the App

```
streamlit run ui.py
```

Open: http://localhost:8501
