
from fastapi import FastAPI, Request
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from knowledge_base import KnowledgeBase
from config import FAQ_FILE, APP_NAME
from ai_engine import generate_answer
from database import create_database, save_conversation, get_conversations
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
app = FastAPI(title=APP_NAME)
limiter = Limiter(key_func=get_remote_address)

app.state.limiter = limiter
app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
knowledge = KnowledgeBase(FAQ_FILE)
faq = knowledge.load_faq()

create_database()


from pydantic import BaseModel, Field


class CustomerQuestion(BaseModel):
    question: str = Field(
        min_length=2,
        max_length=500,
        description="Customer question must be between 2 and 500 characters."
    )


@app.get("/")
def home():
    return {
        "message": "TechStore AI Customer Support API is running!"
    }


@app.post("/chat")
@limiter.limit("5/minute")
def chat(request: Request, customer: CustomerQuestion):

    question = customer.question.strip()

    if not question:
        return {
            "answer": "Please enter a question.",
            "status": "invalid"
        }

    try:
        answer = generate_answer(question, faq)

        if "NEEDS_HUMAN_SUPPORT" in answer:
            final_answer = "Please contact our human support team."
            status = "needs_human_support"
        else:
            final_answer = answer
            status = "answered"

        save_conversation(question, final_answer, status)

        return {
            "question": question,
            "answer": final_answer,
            "status": status
        }

    except Exception as error:
        print("Gemini Error:", error, flush=True)

        return {
               "question": question,
        "answer": "Sorry! We are experiencing a technical issue. Please try again later or contact human support.",
        "status": "error"
        }
@app.get("/conversations")
def conversation_history():

    records = get_conversations()

    return {
        "total_conversations": len(records),
        "conversations": [
            {
                "id": record[0],
                "question": record[1],
                "answer": record[2],
                "status": record[3],
                "created_at": record[4]
            }
            for record in records
        ]
    }