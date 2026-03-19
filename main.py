import requests
import json
from datetime import datetime

def fetch_github_trending():
    """获取 GitHub Trending 今日热门仓库"""
    url = "https://api.github.com/search/repositories"
    params = {
        "q": "created:>=" + datetime.now().strftime("%Y-%m-%d"),
        "sort": "stars",
        "order": "desc",
        "per_page": 10
    }
    headers = {
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "Mozilla/5.0"
    }

    try:
        r = requests.get(url, params=params, headers=headers, timeout=10)
        data = r.json()

        if "items" in data:
            repos = []
            for i, item in enumerate(data["items"][:10]):
                repos.append({
                    "rank": i + 1,
                    "name": item["full_name"],
                    "stars": item["stargazers_count"],
                    "description": (item.get("description") or "")[:60],
                    "language": item.get("language") or "N/A"
                })

            print("=== GitHub 今日热门 TOP 10 ===")
            for repo in repos:
                desc = f" - {repo['description']}" if repo['description'] else ""
                print(f"{repo['rank']}. {repo['name']} ⭐{repo['stars']} [{repo['language']}]{desc}")

            return {"success": True, "count": len(repos), "data": repos}

        raise Exception(f"API error: {data}")

    except Exception as e:
        print(f"Fetch failed: {e}")
        return {"success": False, "error": str(e)}


result = fetch_github_trending()
print(f"\nDone: {json.dumps(result, ensure_ascii=False)}")
