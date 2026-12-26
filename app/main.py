
from fastapi import FastAPI
from app.schemas.chat import ChatRequest, ChatResponse


# Create FastAPI application
app = FastAPI(
    title="A1 Agent API",
    description="AI Agent Backend API",
    version="1.0.0"
)


# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "Welcome to A1 Agent API",
        "status": "running"
    }


# Health check endpoint
@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }


# Chat endpoint
@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    user_message = request.message

    return ChatResponse(
        answer=f"You said: {user_message}",
        success=True
    )
