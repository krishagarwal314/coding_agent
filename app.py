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
    "groq:qwen/qwen3-32b",
    temperature=0
)
model = model.bind_tools([get_weather])


messages = [{"role": "user", "content": "what is the weather in tokyo?"}]
response = model.invoke(messages)
messages.append(response)

for tool_call in response.tool_calls:
    tool_result = get_weather.invoke(tool_call)
    messages.append(tool_result)

final_response = model.invoke(messages)
print(final_response.text)
