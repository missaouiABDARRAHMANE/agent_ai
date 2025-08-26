# simple_huggingface.py
import os
from dotenv import load_dotenv
from langchain_community.llms import HuggingFaceHub

load_dotenv()

def get_huggingface_token():
    """Get Hugging Face API token from environment variables"""
    token = os.getenv("HUGGINGFACEHUB_API_TOKEN")
    if not token:
        raise RuntimeError("HUGGINGFACEHUB_API_TOKEN not found. Add it to your .env file")
    return token

def generate_article(topic):
    """Direct HuggingFaceHub integration without CrewAI"""
    token = get_huggingface_token()
    
    # Create HuggingFaceHub LLM
    llm = HuggingFaceHub(
        repo_id="HuggingFaceH4/zephyr-7b-beta",
        huggingfacehub_api_token=token,
        task="text-generation",
        model_kwargs={
            "temperature": 0.7,
            "max_new_tokens": 1024,
            "top_p": 0.95,
            "repetition_penalty": 1.15,
        }
    )
    
    prompt = f"""
    Write a comprehensive blog article about {topic} with:
    1. Introduction
    2. Latest trends and key players
    3. Target audience and pain points
    4. SEO keywords and data sources
    5. Conclusion with call to action
    
    Format in markdown with clear sections.
    """
    
    response = llm.invoke(prompt)
    return response

if __name__ == "__main__":
    topic = "Machine Learning"
    result = generate_article(topic)
    
    print("=== GENERATED ARTICLE ===")
    print(result)
    
    with open("article_simple.md", "w", encoding="utf-8") as f:
        f.write(result)
    print("\n✅ Article saved: article_simple.md")