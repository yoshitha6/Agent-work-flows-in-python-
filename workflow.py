from typing import List, Dict, Callable

# -----------------------------
# TOOLS
# -----------------------------
def search_tool(query: str) -> str:
    return f"[Search] Found info about: {query}"

def calculator_tool(expression: str) -> str:
    try:
        return f"[Calculator] Result: {eval(expression)}"
    except Exception as e:
        return f"[Calculator Error] {e}"

TOOLS: Dict[str, Callable] = {
    "search": search_tool,
    "calculator": calculator_tool,
}

# -----------------------------
# AGENT STATE
# -----------------------------
class AgentState:
    def __init__(self, goal: str):
        self.goal = goal
        self.thoughts: List[str] = []
        self.actions: List[str] = []
        self.observations: List[str] = []
        self.done = False

# -----------------------------
# AGENT BRAIN
# -----------------------------
def agent_think(state: AgentState) -> Dict[str, str]:
    if len(state.observations) == 0:
        return {
            "thought": "I should search first.",
            "action": "search",
            "input": state.goal,
        }

    if len(state.observations) == 1:
        return {
            "thought": "I can calculate something.",
            "action": "calculator",
            "input": "2 + 2",
        }

    return {
        "thought": "Task complete.",
        "action": "finish",
        "input": "",
    }

# -----------------------------
# AGENT LOOP
# -----------------------------
def run_agent(goal: str):
    state = AgentState(goal)

    print(f"\n🎯 Goal: {goal}\n")

    while not state.done:
        decision = agent_think(state)

        print("🤔 Thought:", decision["thought"])
        state.thoughts.append(decision["thought"])

        action = decision["action"]

        if action == "finish":
            print("✅ Agent finished")
            state.done = True
            break

        tool = TOOLS[action]
        observation = tool(decision["input"])

        state.actions.append(action)
        state.observations.append(observation)

        print("🛠 Action:", action)
        print("👀 Observation:", observation)
        print("-" * 40)

    return state

# -----------------------------
# ENTRY POINT (IMPORTANT)
# -----------------------------
if __name__ == "__main__":
    run_agent("Agentic workflow in Python")
