import requests
import os

class GitHubTool:
    def search_repo(self, query: str):
        try:
            url = "https://api.github.com/search/repositories"
            headers = {
                "Authorization": f"token {os.getenv('GITHUB_TOKEN')}"
            }
            params = {"q": query, "sort": "stars", "per_page": 3}
            r = requests.get(url, headers=headers, params=params)
            r.raise_for_status()
            return r.json()["items"]
        except Exception as e:
            print(f"Error in GitHubTool.search_repo: {e}")
            return {"error": str(e)}