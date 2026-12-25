
import os
import streamlit as st
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


# ----------------------------------
# 1. Load environment variables
# ----------------------------------

load_dotenv()


# ----------------------------------
# 2. Get Gemini API key
# ----------------------------------

def get_api_key():
    # First, check Streamlit Cloud Secrets
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
        if api_key:
            return api_key
    except (KeyError, FileNotFoundError):
        pass

    # If not found, check local .env file
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "Gemini API key not found. "
            "Add GEMINI_API_KEY to your .env file "
            "or Streamlit Secrets."
        )

    return api_key


# ----------------------------------
# 3. Initialize Gemini model
# ----------------------------------

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=get_api_key(),
    temperature=0.7
)


# ----------------------------------
# 4. Create prompt template
# ----------------------------------

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert LinkedIn communication writer.

        Transform casual and ordinary text into
        confident, engaging and professional LinkedIn-style writing.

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


# ----------------------------------
# 5. Create LangChain pipeline
# ----------------------------------

chain = prompt | llm | StrOutputParser()


# ----------------------------------
# 6. Translation function
# ----------------------------------

def translate_to_linkedin(text):

    if not text or not text.strip():
        raise ValueError("Please enter some text to translate.")

    response = chain.invoke({
        "text": text.strip()
    })

    return response
