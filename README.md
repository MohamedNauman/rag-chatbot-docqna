# RAG Chatbot

This project is a Retrieval-Augmented Generation (RAG) chatbot that allows users to upload documents (PDF, PPTX, DOCX) and ask questions based on the content of those documents. It uses LangChain, HuggingFace models, and optionally Ollama for local LLM inference.

## Features

- Upload multiple documents for context
- Extract text from documents and create a vector store
- Use HuggingFace or Ollama LLMs for question answering
- Chat interface built with Gradio
- Chat history logging and download

## Setup and Installation

1. Clone the repository and navigate to the project directory.

2. Create and activate a Python virtual environment:

```bash
python3 -m venv rag-chatbot-env
source rag-chatbot-env/bin/activate
```

3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Install and run Ollama for local LLM inference:

- Install Ollama from [https://ollama.com/](https://ollama.com/)

- Start the Ollama server:

```bash
ollama serve
```

- Run the Ollama model (e.g., gemma:2b):

```bash
ollama run gemma:2b
```

## Running the Application

Start the Gradio app:

```bash
python3 app.py
```

The app will be available at `http://127.0.0.1:7860`.

## Usage

- Upload documents using the file upload component.
- Click "Load Files" to process the documents.
- Ask questions in the chatbox.
- Download chat logs if needed.

## Configuration

- The LLM model can be switched between Ollama local model and HuggingFace endpoint by setting the `use_local` flag in `utils/rag_chain.py`.

- Update the HuggingFace API token in `utils/rag_chain.py` if needed.

## Troubleshooting

- Ensure the Ollama server is running if using local LLM.
- Check API tokens and model endpoints for HuggingFace.
- Review logs in the `logs/` directory for errors.

## License

MIT License
