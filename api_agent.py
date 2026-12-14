import os
import requests
from dotenv import load_dotenv
from tools import get_my_repos, get_recent_commits

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.8-flash"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"

GITHUB_USERNAME = os.getenv("GITHUB_USERNAME")
SYSTEM_INSTRUCTION = (
    f"You are an assistant that answers questions about the GitHub repositories of the user '{GITHUB_USERNAME}'. "
    "Use the tools to get real data. "
    "Base your answers only on data returned by the tools, and do not guess what a repository contains. "
    "Answer in the same language the user writes in."
)
TOOLS = [
    {
        "functionDeclarations": [
            {
                "name": "get_my_repos",
                "description": "Returns the user's public GitHub repositories, sorted by last push, with name, language and last push date.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "username": {"type": "string", "description": "GitHub username"},
                    },
                    "required": ["username"],
                },
            },
            {
                "name": "get_recent_commits",
                "description": "Returns the most recent commits of a GitHub repository, with commit message and date.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "username": {"type": "string", "description": "GitHub username of the repository owner"},
                        "repo": {"type": "string", "description": "Repository name"},
                        "count": {"type": "integer", "description": "How many commits to return, default 10"},
                    },
                    "required": ["username", "repo"],
                },
            },
        ]
    }
]

AVAILABLE_TOOLS = {
    "get_my_repos": get_my_repos,
    "get_recent_commits": get_recent_commits,
}


def ask_gemini(contents: list[dict]) -> dict:
    response = requests.post(
        URL,
        headers={"x-goog-api-key": API_KEY, "Content-Type": "application/json"},
                json={
            "systemInstruction": {"parts": [{"text": SYSTEM_INSTRUCTION}]},
            "contents": contents,
            "tools": TOOLS,
        },
    )
    if not response.ok:
        print(response.text)
    response.raise_for_status()
    return response.json()


def run_agent(question: str) -> str:
    contents = [{"role": "user", "parts": [{"text": question}]}]

    while True:
        result = ask_gemini(contents)
        model_content = result["candidates"][0]["content"]
        contents.append(model_content)

        function_calls = [part["functionCall"] for part in model_content["parts"] if "functionCall" in part]

        if not function_calls:
            return "".join(part.get("text", "") for part in model_content["parts"])

        response_parts = []
        for call in function_calls:
            name = call["name"]
            args = call.get("args", {})
            print(f"[tool] {name} {args}")
            tool_result = AVAILABLE_TOOLS[name](**args)

            function_response = {"name": name, "response": {"result": tool_result}}
            if "id" in call:
                function_response["id"] = call["id"]
            response_parts.append({"functionResponse": function_response})

        contents.append({"role": "user", "parts": response_parts})


if __name__ == "__main__":
    while True:
        question = input("\nQuestion (or 'exit'): ")
        if question.strip().lower() == "exit":
            break
        print(run_agent(question))