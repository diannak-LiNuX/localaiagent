from fastapi import FastAPI
from pydantic import BaseModel
from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

app = FastAPI()

model = OllamaLLM(model="llama3.2")

template = """
You are an expert in answering questions about a pizza restaurant.

Relevant reviews:
{reviews}

Question:
{question}
"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

class Question(BaseModel):
    question: str

@app.post("/chat")
def chat(data: Question):
    reviews = retriever.invoke(data.question)

    response = chain.invoke({
        "reviews": reviews,
        "question": data.question
    })

    return {"response": response}

    st.write(result)