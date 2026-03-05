import ollama

print("AI DevOps Log Analyzer")
print("-----------------------")

logs = input("Paste your log error: ")

response = ollama.chat(
    model="llama3",
    messages=[
        {
            "role": "user",
            "content": f"Explain this DevOps error and how to fix it:\n{logs}"
        }
    ]
)

print("\nAI Explanation:\n")
print(response["message"]["content"])