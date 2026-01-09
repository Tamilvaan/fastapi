import requests

def fetch_github_repo(owner: str, repo: str):
    url = f"https://api.github.com/repos/{owner}/{repo}"
    response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()
    return {
        "owner": data["owner"]["login"],
        "name": data["name"],
        "stars": data["stargazers_count"],
        "url": data["html_url"]
    }
