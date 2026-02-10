from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_ollama import OllamaLLM
from langchain.chains import LLMChain
from tools import search_tool, wiki_tool, save_tool

load_dotenv()

# Define the expected structured output schema
class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]

# Initialize the LLM
llm = OllamaLLM(model="llama3.2")

# Create the output parser for structured data
parser = PydanticOutputParser(pydantic_object=ResearchResponse)

# Define the prompt template
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are a research assistant.

            Answer the user's query thoroughly and provide the output strictly in JSON format matching this structure:

            ```json
            {
              "topic": "string - main topic title",
              "summary": "string - a concise summary",
              "sources": ["list", "of", "sources"],
              "tools_used": ["list", "of", "tools", "used"]
            }
            ```

            Do not include any extra text or explanation.
            """
        ),
        ("human", "{query}"),
    ]
)


# Create an LLMChain using the prompt and LLM
chain = LLMChain(llm=llm, prompt=prompt)

# List your tools (not used automatically here, but could be called manually)
tools = {
    "search": search_tool,
    "wiki": wiki_tool,
    "save": save_tool,
}

def main():
    query = input("🧠 What can I help you research? ")
    print(f"📥 Received query: {query}")

    # Run the LLMChain with the user's query
    response_text = chain.run({"query": query})
    print("📤 Raw LLM response:")
    print(response_text)

    # Try to parse structured response
    try:
        structured_response = parser.parse(response_text)
        print("\n✅ Parsed structured response:")
        print(structured_response)
    except Exception as e:
        print("\n❌ Error parsing response:", e)
        print("🪵 Raw response:")
        print(response_text)

if __name__ == "__main__":
    main()
