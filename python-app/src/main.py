import os
import argparse
from dotenv import load_dotenv
import google.generativeai as genai

from crewai import Agent, Task, Crew, LLM
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()  # ✅ this loads .env

gemini_llm = LLM(
    model="gemini/gemini-1.5-flash",
    api_key=os.getenv("GEMINI_API_KEY")
)


def build_agents():
    api_key = ()

    gemini_llm = LLM(
        model="gemini/gemini-1.5-flash",
        api_key=api_key
    )

    planner = Agent(
        role="Content Planner",
        goal="Plan engaging and factually accurate content on {topic}",
        backstory="You're working on planning a blog article...",
        allow_delegation=False,
        verbose=True,
        llm=gemini_llm
    )

    writer = Agent(
        role="Content Writer",
        goal="Write...",
        backstory="You're writing...",
        allow_delegation=False,
        verbose=True,
        llm=gemini_llm
    )

    editor = Agent(
        role="Editor",
        goal="Edit...",
        backstory="You review...",
        allow_delegation=False,
        verbose=True,
        llm=gemini_llm
    )

    return planner, writer, editor



def build_tasks(planner, writer, editor):
    plan = Task(
        description="Research {topic} and create an SEO-focused outline.",
        expected_output="A content plan with outline, audience analysis, keywords.",
        agent=planner,
    )

    write = Task(
        description="Write the blog article using the planner's outline.",
        expected_output="A complete blog post in markdown format.",
        agent=writer,
    )

    edit = Task(
        description="Polish the draft for clarity, grammar, and consistency.",
        expected_output="A final polished blog post in markdown.",
        agent=editor,
    )
    return plan, write, edit


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-t", "--topic", default="Artificial Intelligence")
    args = parser.parse_args()

    planner, writer, editor = build_agents()
    plan, write, edit = build_tasks(planner, writer, editor)

    crew = Crew(
    agents=[planner, writer, editor],
    tasks=[plan, write, edit],
    verbose=True
)

    print("🚀 Starting crew execution with Gemini...")
    result = crew.kickoff(inputs={"topic": args.topic})

    print("\n=== RESULT ===\n")
    print(result)

    with open("article.md", "w", encoding="utf-8") as f:
        f.write(str(result))
    print("✅ Article saved to article.md")


if __name__ == "__main__":
    main()
