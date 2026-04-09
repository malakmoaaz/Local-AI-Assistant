import gradio as gr
import ollama

# If you downloaded a different model, change this name!
MODEL_NAME = "qwen2.5-coder:1.5b"

def predict(message, history):
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[{'role': 'user', 'content': message}],
        stream=True,
    )
    partial_message = ""
    for chunk in response:
        if 'message' in chunk and 'content' in chunk['message']:
            partial_message += chunk['message']['content']
            yield partial_message

demo = gr.ChatInterface(fn=predict, title="Local AI Assistant")

if __name__ == "__main__":
    demo.launch()