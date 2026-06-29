print("Step 1")
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

# Create FastAPI app
app = FastAPI()

# Allow your website to communicate with the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Later you can replace * with your website URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load AI model
model = OllamaLLM(model="llama3.2")

template = """
You are an expert in answering questions about a pizza restaurant.

Here are some relevant reviews:

{reviews}

Question:
{question}
"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model


class ChatRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "Pizza AI Backend is running!"}


@app.post("/chat")
def chat(request: ChatRequest):
    reviews = retriever.invoke(request.question)

    result = chain.invoke({
        "reviews": reviews,
        "question": request.question
    })

    return {
        "response": result
    }