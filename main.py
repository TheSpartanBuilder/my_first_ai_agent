from dotenv import load_dotenv
from pydanatic import BaseMOdel
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_google_gemini import ChatGoogleGenerativeAI


load_dotenv()

# llm = ChatGoogleGenerativeAI()
llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-pro-preview",
    temperature=1.0,  # Gemini 3.0+ defaults to 1.0
    max_tokens=None,
    timeout=None,
    max_retries=2,
    # other params...
)