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
    "system", """You are an assistant that classifies as Work, Personal or Spam.
    Here are some examples of emails and classification:
    Email: "Dinner at 8 tonight? I’ll bring the wine."  
    Category: Personal
    Email: "You have won a free iPhone! Click here to claim your prize."  
    Category: Spam
    Email: "The Q2 financial report is due by end of day tomorrow."  
    Category: Work"""),
    ("human","{input}")])



chain= prompt | llm

if __name__=="__main__":
    for i in chain.stream(input="Are you free for lunch this weekend?"):
        print(i.content,end="#")