from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
import os

llm= ChatOpenAI(base_url="https://api.groq.com/openai/v1/"
                ,model ="llama-3.1-8b-instant"
                ,api_key=os.getenv("GROQ_API_KEY")
                ,stream_usage=True)

prompt=ChatPromptTemplate.from_messages([(
    "system", """You are an assistant that classifies emails. Respond with Work, Personal or Spam"""),
    ("human","{input}")])



chain= prompt | llm

if __name__=="__main__":
    for i in chain.stream(input="Don't forget the team meeting at 2 PM. Please bring your project updates."):
        print(i.content,end="#")