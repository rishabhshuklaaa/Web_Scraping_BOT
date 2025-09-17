import streamlit as st
import pandas as pd
import os

# --- Page Configuration ---
st.set_page_config(page_title="JobYaari AI Chatbot", page_icon="🤖")
st.title("JobYaari AI Chatbot 🤖")

# --- Load Data ---
csv_file_path = "jobyaari_all_jobs.csv"

if not os.path.exists(csv_file_path):
    st.error(f"{csv_file_path} not found.")
    st.stop()

df = pd.read_csv(csv_file_path)

# --- Chat memory ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display old messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- Main Chat ---
if prompt := st.chat_input("Ask me about jobs..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    response = ""

    # --- Handle queries ---
    query = prompt.lower()

    # Case 1: Total jobs
    if "how many total job" in query:
        total = len(df)
        response = f"There are **{total}** total jobs available."

    # Case 2: Category-wise count
    elif "how many jobs in" in query:
        found = False
        for cat in df['Category'].dropna().unique():
            if cat.lower() in query:
                count = len(df[df['Category'].str.lower() == cat.lower()])
                response = f"There are **{count}** jobs in **{cat}** category."
                found = True
                break
        if not found:
            response = "I could not find that category. Try Engineering, Marketing, Finance, etc."

    # Case 3: Show jobs in a category
    elif "category" in query:
        found = False
        for cat in df['Category'].dropna().unique():
            if cat.lower() in query:
                jobs = df[df['Category'].str.lower() == cat.lower()][['Title', 'URL']]
                if not jobs.empty:
                    response = "Here are the jobs:\n" + "\n".join(
                        [f"- [{row['Title']}]({row['URL']})" if 'URL' in jobs.columns else f"- {row['Title']}" 
                         for _, row in jobs.iterrows()]
                    )
                else:
                    response = f"Sorry, no jobs found in **{cat}** category."
                found = True
                break
        if not found:
            response = "I could not match your category request. Please try again."

    # Default fallback
    else:
        response = "I can search by category or tell you job counts. Example: 'show me all jobs in Engineering category' or 'how many total jobs are available'."

    # Display response
    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})
