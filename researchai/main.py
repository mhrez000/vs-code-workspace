from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_ollama import OllamaLLM
from langchain.agents import create_tool_calling_agent, AgentExecutor
from tools import search_tool, wiki_tool, save_tool

print("✅ Starting script...")  # DEBUG

load_dotenv()

class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]

print("✅ Model class loaded")  # DEBUG

llm = OllamaLLM(model="llama3")
print("✅ LLM loaded")  # DEBUG

parser = PydanticOutputParser(pydantic_object=ResearchResponse)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a research assistant. Use tools when needed. Reply ONLY using this format:\n{format_instructions}"
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{query}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(format_instructions=parser.get_format_instructions())

print("✅ Prompt prepared")  # DEBUG

tools = [search_tool, wiki_tool, save_tool]
print("✅ Tools loaded")  # DEBUG

agent = create_tool_calling_agent(
    llm=llm,
    prompt=prompt,
    tools=tools
)

agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
print("✅ Agent executor ready")  # DEBUG

query = input("🧠 What can I help you research? ")  # This might be where it hangs
print("📥 Received query:", query)

raw_response = agent_executor.invoke({"query": query})
print("📤 Agent response received")

try:
    structured_response = parser.parse(raw_response.get("output"))
    print("✅ Parsed Output:")
    print(structured_response)
except Exception as e:
    print("❌ Error parsing response:", e)
    print("🪵 Raw response:", raw_response)
