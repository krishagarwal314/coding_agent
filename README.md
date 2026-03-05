# Basic LangChain Agent (Weather Tool)

A minimal example of building an **LLM agent using LangChain** that can call a tool to answer a question.
The agent uses a simple weather tool and decides when to call it based on the user query.

This project is meant as a **learning example for tool calling and agents in LangChain**.

---

## Overview

This script demonstrates:

* Creating a **tool** using LangChain
* Initializing a **chat model**
* Building a **basic agent**
* Allowing the agent to **call tools when needed**

In this example, the agent calls a weather tool to answer a question about the weather in a city.

---

## Tech Stack

* Python
* LangChain
* Groq LLM API
* python-dotenv

The model used:

* llama-3.3-70b-versatile via Groq

---

## Project Structure

```
.
├── main.py
├── .env
└── README.md
```

---

## Setup

### 1. Clone the repository

```
git clone https://github.com/your-username/langchain-weather-agent.git
cd langchain-weather-agent
```

### 2. Install dependencies

```
pip install langchain langchain-groq python-dotenv
```

### 3. Add environment variables

Create a `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

## Running the Project

Run the script:

```
python main.py
```

Example query used in the script:

```
What is the weather in Tokyo?
```

Example output:

```
The weather in Tokyo is sunny and 25°C.
```

---

## How It Works

1. A **weather tool** is defined using `@tool`.
2. A **chat model** is initialized using Groq.
3. The tool is **bound to the model**.
4. An **agent** is created that can decide when to use the tool.
5. The agent receives a user query and calls the weather tool if needed.

---

## Purpose

This project is part of my learning process exploring:

* LLM agents
* Tool calling
* LangChain workflows

---

## Future Improvements

Possible extensions:

* Connect to a real weather API
* Add multiple tools
* Add conversation memory
* Build a simple API or UI

---

## License

MIT
