
import os
import time
from pathlib import Path
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


# Load API keys
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GROQ_API_KEY or not GOOGLE_API_KEY:
    raise ValueError("API keys missing in .env")


# 1. Load Gemini Embeddings
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)


# 2. Load context
ROOT = Path(__file__).parent
DB_DIR = ROOT / "chroma_db"
CONTEXT_FILE = ROOT / "context.txt"

if not (DB_DIR / "chroma.sqlite3").exists():

    text = CONTEXT_FILE.read_text(encoding="utf-8")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    documents = splitter.create_documents([text])

    vector_store = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory=str(DB_DIR)
    )

else:
    vector_store = Chroma(
        persist_directory=str(DB_DIR),
        embedding_function=embeddings
    )


# 3. Create Retriever
retriever = vector_store.as_retriever(
    search_kwargs={"k": 4}
)


# 4. Load Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)


# 5. Create Prompt
prompt = ChatPromptTemplate.from_template("""
Answer using ONLY the information available in the context.

If the answer is not present in the context, respond exactly:
I don't know

Context:
{context}

Question:
{question}

Answer:
""")


# 6. Format Documents
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


# 7. Create RAG Chain
rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | prompt
    | llm
    | StrOutputParser()
)


# 8. Ask Questions
print("RAG Bot Ready! Type 'exit' to stop.")

while True:

    question = input("\nYou: ").strip()

    if question.lower() in ["exit", "quit"]:
        break

    if not question:
        continue

    start = time.perf_counter()

    answer = rag_chain.invoke(question)

    latency = (time.perf_counter() - start) * 1000

    print("\nBot:", answer)
    print(f"Latency: {latency:.0f} ms")
