
import os
import chromadb
from pypdf import PdfReader
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)

# Read PDF
PDF_PATH = "college_handbook.pdf"

print("Reading college PDF...")

reader = PdfReader(PDF_PATH)
full_text = ""

for page in reader.pages:
    text = page.extract_text()
    if text:
        full_text += text + "\n"

if not full_text.strip():
    raise ValueError("No readable text found in the PDF.")

print(f"PDF loaded! Pages: {len(reader.pages)}")

# Split text into chunks
def create_chunks(text, chunk_size=1000, overlap=150):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


chunks = create_chunks(full_text)
print(f"Created {len(chunks)} text chunks.")

# Store chunks in ChromaDB
db_client = chromadb.PersistentClient(path="./college_vector_db")

collection = db_client.get_or_create_collection(
    name="college_handbook"
)

collection.upsert(
    ids=[f"chunk_{i}" for i in range(len(chunks))],
    documents=chunks
)

print("College PDF stored in vector database!")

# Ask questions
def ask_question(question):
    results = collection.query(
        query_texts=[question],
        n_results=3
    )

    relevant_chunks = results["documents"][0]

    context = "\n\n".join(relevant_chunks)

    prompt = f"""
You are a helpful college information assistant.

Answer the student's question using ONLY the
information provided in the context below.

If the answer is not available in the context,
clearly say that the handbook does not contain
enough information to answer.

Context:
{context}

Student question:
{question}

Answer:
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


# Chat loop
print("\n===== COLLEGE PDF CHATBOT =====")
print("Ask questions about your college handbook.")
print("Type 'exit' to stop.\n")

while True:
    question = input("You: ").strip()

    if question.lower() == "exit":
        print("Goodbye!")
        break

    if not question:
        continue

    try:
        answer = ask_question(question)
        print("\nChatbot:", answer, "\n")

    except Exception as error:
        print("\nError:", error, "\n")
