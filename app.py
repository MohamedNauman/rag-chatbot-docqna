import gradio as gr
import os, tempfile
from utils.file_parser import extract_text
from utils.vector_store import prepare_vector_store
from utils.rag_chain import build_qa_chain

chat_history = []
qa_chain = None

def load_files(files):
    global qa_chain
    full_text = ""
    if not files:
        return "No files uploaded."

    file_list = files if isinstance(files, list) else [files]

    for file in file_list:
        ext = file.name.split(".")[-1].lower() if hasattr(file, 'name') and file.name else "txt"
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            tmp.write(file.read() if hasattr(file, 'read') else open(file.name, 'rb').read())
            tmp_path = tmp.name
        extracted = extract_text(tmp_path, ext)
        full_text += extracted + "\n"
        os.remove(tmp_path)

    vectordb = prepare_vector_store(full_text)
    qa_chain = build_qa_chain(vectordb)
    return "Documents Loaded. Ask your questions."

def respond(message, history):
    global qa_chain, chat_history
    if not qa_chain:
        return [{"role": "assistant", "content": "Please Upload documents first."}], history
    try:
        result = qa_chain.invoke({"query": message})
        answer = result["result"]
        sources = "\n\n**Sources:**\n" + "\n".join(set(doc.metadata.get("source", "Uploaded File") for doc in result["source_documents"]))
        response = answer + sources
    except Exception as e:
        response = f"Error: {str(e)}"

    chat_history.append({"role": "user", "content": message})
    chat_history.append({"role": "assistant", "content": response})
    history += [{"role": "user", "content": message}, {"role": "assistant", "content": response}]

    os.makedirs("logs", exist_ok=True)
    with open("logs/chat_log.txt", "a") as f:
        f.write(f"User: {message}\nBot: {response}\n\n")

    return history, history

def download_chat_log():
    path = "logs/chat_log.txt"
    if not os.path.exists(path):
        open(path, "w").write("Chat log is empty.")
    return path

with gr.Blocks() as demo:
    gr.Markdown("RAG ChatBot for PDFs, PPTX, DOCX")
    with gr.Row():
        file_upload = gr.File(file_types=[".pdf", ".pptx", ".docx"], file_count="multiple", label="Upload Documents")
        file_status = gr.Textbox(label="Status")
    load_btn = gr.Button("Load Files")
    chatbot = gr.Chatbot(label="Chat", type="messages")
    msg = gr.Textbox(label="Ask a Question")
    download_btn = gr.Button("Download Chat log")
    chat_file = gr.File(label="Downloadable Chat Log")

    load_btn.click(fn=load_files, inputs=file_upload, outputs=file_status)
    msg.submit(respond, [msg, chatbot], [chatbot, chatbot])
    download_btn.click(fn=download_chat_log, inputs=[], outputs=chat_file)

if __name__ == "__main__":
    demo.launch(share=True)