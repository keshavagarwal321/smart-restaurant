from langchain_google_genai import ChatGoogleGenerativeAI  # type: ignore
import os

# Initialize Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7,
    max_tokens=2048,
    api_key=os.getenv("GOOGLE_API_KEY")
)
