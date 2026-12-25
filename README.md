\# College PDF Chatbot — AI-Powered Document Q\&A



An AI-powered chatbot that answers questions from college handbook PDFs using Retrieval-Augmented Generation (RAG).



\## Features



\- Extracts text from PDF documents using PyPDF.

\- Splits documents into smaller text chunks.

\- Generates vector embeddings using ChromaDB.

\- Retrieves relevant document sections using semantic search.

\- Uses Google Gemini to generate contextual answers.

\- Reduces hallucinations by instructing the model to answer only from retrieved context.

\- Stores document embeddings persistently.



\## Tech Stack



\- Python

\- Google Gemini API

\- ChromaDB

\- PyPDF

\- python-dotenv

\- Retrieval-Augmented Generation (RAG)



\## Project Architecture



1\. PDF Document Loading

2\. Text Extraction

3\. Text Chunking

4\. Embedding Generation

5\. Vector Database Storage

6\. Semantic Retrieval

7\. Gemini Answer Generation



\## Project Structure



```text

College-PDF-Chatbot/

├── college\_pdf\_chatbot.py

├── requirements.txt

├── .env

├── .gitignore

└── README.md

```



\## Installation



\### 1. Clone the repository



```bash

git clone https://github.com/bhavishyachaitanya1-source/college-pdf-chatbot.git
cd college-pdf-chatbot

```



\### 2. Create a virtual environment



```bash

python -m venv venv

```



Activate it on Windows:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\### 3. Install dependencies



```bash

pip install -r requirements.txt

```



\### 4. Configure the Gemini API key



Create a `.env` file:



```text

GEMINI\_API\_KEY=your\_actual\_api\_key

```



Get an API key from \[Google AI Studio](https://aistudio.google.com/app/apikey).



\### 5. Add your own PDF



Place a text-based PDF in the project folder and name it:



```text

college\_handbook.pdf

```



\### 6. Run the chatbot



```bash

python college\_pdf\_chatbot.py

```



\## Example Questions



\- What are the attendance requirements?

\- What are the examination rules?

\- What is the purpose of the student handbook?



\## Security



\- API keys are stored in environment variables.

\- The `.env` file is excluded from Git.

\- Virtual environments and generated vector databases are excluded from version control.

\- PDF documents are not included in the repository.



\## Future Improvements



\- Support multiple PDF documents.

\- Add a web-based chatbot interface.

\- Add source citations to generated answers.

\- Improve document chunking and retrieval.

\- Add conversation memory.



\## Author



Developed as an AI Agent and RAG learning project.

