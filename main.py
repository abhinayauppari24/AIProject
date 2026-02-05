from dotenv import load_dotenv
load_dotenv()

from graph import build_graph

if __name__ == "__main__":
    app = build_graph()

    task = input("Enter task: ")
    result = app.invoke({"task": task})

    print("\n=== FINAL ANSWER ===\n")
    print(result["final"])
