import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import get_my_repos, get_recent_commits

load_dotenv()
MODEL = "gemini-3.8-flash"
GITHUB_USERNAME = os.getenv("GITHUB_USERNAME")
SYSTEM_INSTRUCTION = (
    f"You are an assistant that answers questions about the GitHub repositories of the user '{GITHUB_USERNAME}'. "
    "Use the tools to get real data. "
    "Base your answers only on data returned by the tools, and do not guess what a repository contains. "
    "Answer in the same language the user writes in."
)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

config = types.GenerateContentConfig(
    system_instruction=SYSTEM_INSTRUCTION,
    tools=[get_my_repos, get_recent_commits],
)


def run_agent(question: str) -> str:
    chat = client.chats.create(model=MODEL, config=config)
    response = chat.send_message(question)
    return response.text


if __name__ == "__main__":
    while True:
        question = input("\nQuestion (or 'exit'): ")
        if question.strip().lower() == "exit":
            break
        print(run_agent(question))