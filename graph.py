from langgraph.graph import StateGraph

from agents.planner import planner_agent
from agents.executor import executor_agent
from agents.verifier import verifier_agent

from typing import TypedDict

def build_graph():
    class State(TypedDict):
        task: str
        plan: dict
        result: list
        final: str
    graph = StateGraph(State)

    graph.add_node("planner", lambda s: {"plan": planner_agent(s["task"])})
    graph.add_node("executor", lambda s: {"result": executor_agent(s["plan"])})
    graph.add_node("verifier", lambda s: {"final": verifier_agent(str(s["result"]))})

    graph.set_entry_point("planner")
    graph.add_edge("planner", "executor")
    graph.add_edge("executor", "verifier")

    graph.set_finish_point("verifier")
    return graph.compile()
