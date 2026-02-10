from langchain_ollama.llms import OllamaLLM
from langchain.prompts import ChatPromptTemplate

model = OllamaLLM(model="llama3.2")

template = """You are an expert in answering questions about a pizza restaurant.

Here are some relevant reviews: {reviews}

Here is the question to answer: {question}
"""

prompt = ChatPromptTemplate.from_template(template)

chain = prompt | model

result = chain.invoke({"reviews": [], "question": "What is the best pizza topping?"})

print(result)
