import os
from dotenv import load_dotenv
from langchain.chat_models import ChatOpenAI

# Load environment variables from .env
load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")

# Initialize the LLM
llm = ChatOpenAI(temperature=0, openai_api_key=openai_api_key)

# Example queries
response_math = llm.predict("What is 12 + 7?")
response_fact = llm.predict("Who is the president of France?")

print("Math Response:", response_math)
print("Fact Response:", response_fact)
