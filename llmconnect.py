from google import genai
from google.genai import types
from dotenv import load_dotenv
from os import getenv
from tools import retrieveLatestLegalNews
load_dotenv()
from csv import reader
from random import choice
from time import sleep

client =genai.Client(
    api_key=getenv("GEMINI_API_KEY")
)



def readSystemInstructions(filename: str) -> str:
    with open("systemInstruction/"+filename, "r") as file:
        return file.read()
    
def newsAgent():
    source = retrieveLatestLegalNews()
    prompt = f"""Legal News Source: {source}"""

    response = client.models.generate_content(
        model = "gemini-2.0-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction= readSystemInstructions("legalNewsCompiler.txt"),
            temperature=0.3
        )
    )

    return response.text 

def constitutionAgent() -> str:
    articles =[] 
    with open("dataset/Constitution Of India.csv", "r") as file:
        csv_reader = reader(file,delimiter='"')
        for row in list(csv_reader)[1:]:
            articles.append(row)
    

    randomArticle = choice(articles)
    prompt = f"""Article: {randomArticle} \n Do your job as well as you can """

    response = client.models.generate_content(
        model = "gemini-2.0-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction= readSystemInstructions("constitutionalLawAgent.txt"),
            temperature=0.3
        )
    )

    return response.text


def legalJoke() -> str:
    response = client.models.generate_content(
        model = "gemini-2.0-flash",
        contents="Tell me a legal joke",
        config=types.GenerateContentConfig(
            system_instruction= readSystemInstructions("legalJoke.txt"),
            temperature=1.0
        )
    )

    return response.text


def emailAgent(news: str, constitution: str, joke: str) -> str:
    prompt = f"""Legal News: {news} \n
    Constitution: {constitution} \n
    Legal Joke: {joke}"""

    response = client.models.generate_content(
        model = "gemini-2.0-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction= readSystemInstructions("emailCompilationAgent.txt"),
            temperature=0.3
        )
    )
    if "```html" in response.text and "```" in response.text:

        return response.text.split("```html")[1].split("```")[0]
    
    return "Error"
if __name__ == "__main__":
   #print(newsAgent())
   #print(constitutionAgent())
   #print(legalJoke())

   news = newsAgent()
   sleep(5)
   constitution = constitutionAgent()
   sleep(5)
   joke = legalJoke()
   sleep(5)
   print(emailAgent(news, constitution, joke))
   pass
    
