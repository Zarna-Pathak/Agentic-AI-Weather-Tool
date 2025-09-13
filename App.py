import os
import streamlit as st
from langchain.agents import initialize_agent, AgentType, Tool
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

# ========== CONFIG ==========
GOOGLE_API_KEY=os.getenv("GOOGLE_API_KEY")

def get_weather(city:str) -> str:
    fake_data = {
        "delhi": "Sunny, 32°C",
        "new york": "Rainy, 18°C",
        "london": "Cloudy, 20°C"
    }
    return fake_data.get(city.lower(), "Weather data not available")

def addition(numbers:str)->str:
    """Takes two numbers separated by space and returns their sum."""
    try:
        a, b = map(float, numbers.split())
        return str(a + b)
    except:
        return "Please provide two numbers separated by space (e.g. '5 10')."

# ========== DEFINE TOOL ==========
weather_tool = Tool(
    name="WeatherTool",
    func=get_weather,
    description="useful for getting current weather for a city. Input should be a city name."
)

addition_tool = Tool(
    name="AdditionTool",
    func=addition,
    description="Useful for adding two numbers. Input should be two numbers separated by a space."
)

# ========== LLM ==========
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0)

# ========== AGENT ==========
agent = initialize_agent(
    tools=[weather_tool, addition_tool],
    llm=llm,
    agent=AgentType.STRUCTURED_CHAT_ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

# ========== STREAMLIT UI ==========
st.title("AI Assistant")

st.markdown("""
### 🔧 Available Tools
- **WeatherTool** → Ask about the weather in a city (e.g., *"What's the weather in Delhi?"*)  
- **AdditionTool** → Add two numbers (e.g., *"Add 12 and 8"* or just *"12 8"*)  
""")

user_input = st.text_input("Ask me about the weather:")

if st.button("Ask"):
    if user_input:
        with st.spinner("Thinking"):
            response=agent.run(user_input)
        st.success("Answer: ")
        st.write(response)

    else:
        st.warning("Please enter a question.")