from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.services import router as services_router
from app.routes.incidents import router as incidents_router
from app.routes.users import router as users_router
from app.routes.logs import router as logs_router
from app.routes.comments import router as comments_router
from app.routes.auth import router as auth_router
from app.routes.documents import router as documents_router
from app.routes.embeddings import router as embeddings_router
from app.routes.search import router as search_router
from app.routes import rag
from app.routes import ai_analysis


app = FastAPI(
    title="OpsMind AI",
    description="AI-powered IT Incident Management Platform",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://opsmind-ai-frontend.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.get("/")
def root():
    return {
        "message": "OpsMind AI API is running",
        "status": "success"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

app.include_router(services_router)
app.include_router(incidents_router)
app.include_router(users_router)
app.include_router(logs_router)
app.include_router(comments_router)
app.include_router(auth_router) 
app.include_router(documents_router)
app.include_router(embeddings_router)
app.include_router(search_router)
app.include_router(rag.router)
app.include_router(ai_analysis.router)
