
import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file")

# Initialize Gemini through LangChain
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
    temperature=0.9
)

# Create prompt template
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert LinkedIn communication writer.

        Your job is to transform casual and ordinary text
        into confident, engaging and professional language.

        Follow these rules:

        1. Preserve the original meaning.
        2. Use confident and engaging language.
        3. Make the writing sound natural and human.
        4. Improve grammar and sentence structure.
        5. Never invent achievements or experiences.
        6. Add relevant LinkedIn hashtags.
        7. Avoid unnecessary corporate jargon.
        8. Return only the rewritten content.
        """
    ),
    (
        "human",
        "Transform this text into LinkedIn style:\n\n{text}"
    )
])

# Create LangChain processing pipeline
chain = prompt | llm | StrOutputParser()


# Translation function
def translate_to_linkedin(text):

    if not text or not text.strip():
        raise ValueError("Please enter some text to translate.")

    response = chain.invoke({
        "text": text
    })

    return response
