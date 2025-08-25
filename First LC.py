# This code demonstrates a simple way of forming a prompt and using it to chain with a model

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()

def main():
    print(demosimple.__doc__)
    demosimple()
    
def demosimple():
    """
    This function demonstrates a simple use of LCEL (LangChain Expression Language)
    to create a custom Chain with the Prompt and Model.
    """

    # Create the Prompt Template using ChatPromptTemplate (for 2024+ versions)
    prompt = ChatPromptTemplate.from_messages([
        ("user", "Tell me a few key achievements of {name}")
    ])

    # Create the LLM Object (choose between OpenAI or Gemini)
    model = ChatOpenAI(model_name="gpt-4o-mini",
                       openai_api_key=os.getenv("OPENAI_API_KEY"),
                       temperature=0.5)
    #model = ChatGoogleGenerativeAI(model="gemini-2.0-flash", 
    #                              google_api_key=os.getenv("GOOGLE_API_KEY"),
    #                              temperature=0.5)

    # Create the Chain
    chain = prompt | model

    # Invoke the Chain
    response = chain.invoke({"name": "Albert Einstein"})
    print(response)
    print(response.content)


if __name__ == "__main__":
    main()

