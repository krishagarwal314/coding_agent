import os
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.tools import tool

@tool
def get_weather(city: str) -> str:
    """Get the weather for a given city."""
    return f"The weather in {city} is sunny and 25°C."

model = init_chat_model(
    "groq:llama-3.3-70b-versatile",
    temperature=0
).bind_tools([get_weather])

agent = create_agent(
    model=model,
    tools=[get_weather],
    system_prompt="Use the weather tool whenever someone asks about weather."
)

response = agent.invoke({"messages": [{"role": "user", "content": "What is the weather in Tokyo?"}]})
print(response)
print(response["messages"][-1].content)