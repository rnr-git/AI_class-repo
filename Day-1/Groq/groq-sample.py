import llm

model = llm.get_model("groq/openai/gpt-oss-120b")

response = model.prompt("Explain  API KEY in simple words")

print(response.text())
