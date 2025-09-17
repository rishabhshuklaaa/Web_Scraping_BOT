import pandas as pd
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_experimental.agents.agent_toolkits import create_csv_agent

# --- Load API Key and Set Up ---
load_dotenv()

# Check if the API key is loaded
if "GOOGLE_API_KEY" not in os.environ:
    print("Error: GOOGLE_API_KEY not found. Please create a .env file.")
    exit()

# Initialize the AI model (Gemini)
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.7)

# The path to our data file
csv_file_path = 'jobyaari_all_jobs.csv'

# --- Create the AI Agent ---
# This is the magic of LangChain. It creates an agent that understands
# our CSV file and can use the AI model to answer questions about it.
agent = create_csv_agent(llm, csv_file_path, verbose=True, allow_dangerous_code=True)

print("Chatbot: Hello! I am an AI-powered job assistant. How can I help you today?")
print("Chatbot: Type 'quit' to exit.")

# --- Main Chat Loop ---
while True:
    user_query = input("\nYou: ").strip()

    if user_query.lower() == 'quit':
        print("Chatbot: Goodbye!")
        break
    
    # If the user enters a query, ask the agent to find an answer
    if user_query:
        try:
            # We "invoke" the agent with the user's query
            response = agent.invoke({"input": user_query})
            print("\nChatbot:", response['output'])
        except Exception as e:
            print(f"\nChatbot: I'm sorry, an error occurred: {e}")