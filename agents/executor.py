from tools.github_tool import GitHubTool
from tools.weather_tool import WeatherTool

github = GitHubTool()
weather = WeatherTool()

def executor_agent(plan: dict):
    try:
        results = []

        for step in plan["steps"]:
            if step["action"] == "github_search":
                results.append({
                    "tool": "github",
                    "output": github.search_repo(step["input"])
                })

            elif step["action"] == "weather_lookup":
                results.append({
                    "tool": "weather",
                    "output": weather.get_weather(step["input"])
                })

        return results
    except Exception as e:
        print(f"Error in executor_agent: {e}")
        return {"error": str(e)}
