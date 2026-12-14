import requests

GITHUB_API = "https://api.github.com"


def get_my_repos(username: str) -> list[dict]:
    """Returns the user's public GitHub repositories, sorted by last push, with name, language and last push date."""
    url = f"{GITHUB_API}/users/{username}/repos"
    response = requests.get(url, params={"sort": "pushed", "per_page": 30})
    response.raise_for_status()
    repos = response.json()
    return [
        {
            "name": repo["name"],
            "language": repo["language"],
            "pushed_at": repo["pushed_at"],
        }
        for repo in repos
    ]

def get_recent_commits(username: str, repo: str, count: int = 10) -> list[dict]:
    """Returns the most recent commits of a GitHub repository, with commit message and date."""
    url = f"{GITHUB_API}/repos/{username}/{repo}/commits"
    response = requests.get(url, params={"per_page": count})
    response.raise_for_status()
    commits = response.json()
    return [
        {
            "message": c["commit"]["message"],
            "date": c["commit"]["author"]["date"],
        }
        for c in commits
    ]

if __name__ == "__main__":
    print(get_recent_commits("miriStudy123", "practicode-5-CVsite"))