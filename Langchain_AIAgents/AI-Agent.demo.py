from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from dotenv import load_dotenv
from langchain_community.tools import DuckDuckGoSearchRun
import requests
import os

load_dotenv()

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")

search_tool = DuckDuckGoSearchRun()



llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

@tool
def get_weather_city(city : str) -> dict:
    """
    This function fetches the current weather data for a given city
    """

    url = f'https://openweathermap.org{city}&appid={ecc4db5edc6e436aa29725d88fe5469a}'

    response = requests.get(url)

    data = response.json()

    return (
        f"City: {data['name']}\n"
        f"Temperature: {data['main']['temp']}°C\n"
        f"Weather: {data['weather'][0]['description']}"
    )


from langchain.agents import create_react_agent, AgentExecutor
from langchain import hub

prompt = hub.pull("hwchase17/react")

agent = create_react_agent(
    llm = llm,
    prompt = prompt,
    tools = [search_tool, get_weather_city]
)

agent_executor = AgentExecutor(
    agent = agent,
    tools = [search_tool, get_weather_city],
    verbose = True

)

response = agent_executor.invoke({'input':"Find the capital of Telangana, then find it's current weather condition"})

print(response)

print(response['output'])