import gradio as gr
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

def ask_ai(question):
    response = client.responses.create(
        model="gpt-3.5-turbo", 
        input=question
    )
    return response.output_text

demo = gr.Interface(
    fn=ask_ai,
    inputs="text",
    outputs="text",
    title="Ai Assistant"
)

if __name__ == "__main__":
    demo.launch()
