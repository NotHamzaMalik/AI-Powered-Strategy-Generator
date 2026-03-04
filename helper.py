from langchain_classic.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
import os
import json
import tempfile
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0
)

prompt = ChatPromptTemplate.from_template(
    "You are an AI business strategist. Generate 3 innovative business ideas, "
    "provide short strategy plans for each, and suggest 5 actionable next steps "
    "for the topic: {topic}."
)

def generate_strategy(topic):
    chain = prompt | llm
    response = chain.invoke({"topic": topic})
    return response.content