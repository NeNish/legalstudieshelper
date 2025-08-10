from llmconnect import newsAgent, constitutionAgent, legalJoke, emailAgent
from time import sleep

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
    
    pass