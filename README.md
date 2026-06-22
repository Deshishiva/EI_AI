# DESHI IntelliPlant AI

### Industrial Knowledge Intelligence Platform

DESHI IntelliPlant AI is an AI-powered document intelligence platform designed to help engineers and industrial professionals quickly access information from technical documents.
Instead of manually searching through lengthy manuals, SOPs, and industrial documentation, users can upload PDF documents and ask questions in natural language. The system extracts the document content and uses Google's Gemini AI to generate answers based on the uploaded information.

---

## Problem Statement

Industrial environments generate a large number of documents such as:

* Standard Operating Procedures (SOPs)
* Maintenance Manuals
* Equipment Documentation
* Safety Guidelines
* Training Materials
* Technical Reports

Finding specific information inside these documents can be time-consuming and inefficient.

DESHI IntelliPlant AI aims to simplify this process by transforming static documents into an interactive AI-powered knowledge assistant.

---

## Features

* Upload industrial PDF documents
* Ask questions in natural language
* AI-generated responses using Google Gemini
* FastAPI-powered backend
* Modern React-based user interface
* Document-based question answering
* Simple and user-friendly dashboard

---

## Technology Stack

### Frontend

* React.js
* Axios
* HTML
* CSS

### Backend

* FastAPI
* Python
* pypdf
* Google Gemini API
* python-dotenv

### Development Tools

* VS Code
* Git
* GitHub
* npm
* Virtual Environment (venv)

---

## Project Structure

ET_AI/

├── frontend/

│ ├── src/

│ ├── public/

│ ├── App.jsx

│ ├── App.css

│ └── package.json

│

├── backend/

│ ├── uploads/

│ ├── venv/

│ ├── .env

│ ├── main.py

│ └── test_gemini.py

│

└── README.md

---


### Clone Repository

```bash
git clone https://github.com/Deshishiva/EI_AI.git

```

## How the System Works

DESHI IntelliPlant AI follows a simple document question-answering workflow.

### Step 1

The user uploads an industrial PDF document.

### Step 2

The backend extracts the text from the uploaded PDF using the `pypdf` library.

### Step 3

The extracted text is temporarily stored in memory.

### Step 4

The user asks a question in natural language.

### Step 5

The document text and user question are sent to Google's Gemini API.

### Step 6

Gemini analyzes the document content and generates an answer.

### Step 7

The generated answer is displayed in the React interface.

---

## Workflow

PDF Upload

↓

Extract Text from PDF

↓

Store Extracted Text

↓

User Asks a Question

↓

Send Document Context + Question to Gemini

↓

Generate Answer

↓

Display Result in React UI

---

## Example Use Case

Upload:

```text
Industrial_Maintenance_Manual.pdf
```

Ask:

```text
What is preventive maintenance?
```

Response:

```text
Preventive maintenance is a planned maintenance activity performed regularly to reduce equipment failure and improve operational efficiency.
```

---

## Real-World Applications

* Industrial knowledge management
* Equipment troubleshooting
* Technical documentation search
* Manufacturing SOP assistance
* Training and onboarding support
* Maintenance document intelligence

---

## Current Limitations

This project is currently a Minimum Viable Product (MVP).

The application works best with text-based PDF documents. Scanned or image-based PDFs may not always return accurate answers because the text extraction process depends on readable text inside the document.

---

## Future Enhancements

* OCR support for scanned documents
* Multiple document upload
* Semantic search using vector databases
* Chat history and conversation memory
* Voice-based document interaction
* Authentication and role management
* Document summarization
* Citation and source highlighting

---

## Why We Built This Project

Engineers and industrial professionals often spend significant time searching through lengthy manuals and technical documents.

DESHI IntelliPlant AI demonstrates how Generative AI can transform static documents into an interactive knowledge assistant, making information retrieval faster, easier, and more accessible.

---

## Project Status

Current Version: MVP (Minimum Viable Product)

Status: Functional Prototype for Hackathon Submission

---

## Author

Shiva Kumar Deshi

GitHub:
https://github.com/Deshishiva


Project Repository:
https://github.com/Deshishiva/EI_AI.git

Portfolio:
https://portfolio-hph2.vercel.app/

Built using React, FastAPI, Python, and Google Gemini AI.
