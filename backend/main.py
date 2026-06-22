from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pypdf import PdfReader
from dotenv import load_dotenv
import google.generativeai as genai
import os

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")

app = FastAPI(title="ET AI - IntelliPlant")

# Allow React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Store extracted text
documents = {}


@app.get("/")
def home():
    return {
        "project": "ET AI - Industrial Knowledge Intelligence",
        "status": "Running"
    }


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    try:
        os.makedirs("uploads", exist_ok=True)

        file_path = os.path.join(
            "uploads",
            file.filename
        )

        # Save uploaded PDF
        with open(file_path, "wb") as f:
            f.write(await file.read())

        # Extract text
        reader = PdfReader(file_path)
        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        documents[file.filename] = text

        print(f"Uploaded: {file.filename}")
        print(f"Characters: {len(text)}")

        return {
            "message": "PDF uploaded successfully",
            "filename": file.filename,
            "characters": len(text)
        }

    except Exception as e:
        return {
            "error": str(e)
        }


@app.get("/ask")
def ask(question: str):
    try:
        if not documents:
            return {
                "answer": "Please upload a document first."
            }

        context = ""

        for filename, text in documents.items():
            context += f"""
Document: {filename}

{text[:15000]}

-----------------------------------
"""

        prompt = f"""
You are IntelliPlant AI, an Industrial Knowledge Intelligence Assistant.

Answer ONLY using the uploaded documents.

Documents:
{context}

Question:
{question}

If the answer is not present in the documents, reply exactly:
Information not found in uploaded documents.
"""

        response = model.generate_content(prompt)

        return {
            "question": question,
            "answer": response.text
        }

    except Exception as e:
        return {
            "error": str(e)
        }