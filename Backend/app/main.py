from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.analyze import router
from app.security.rate_limit import RateLimiter
from app.security.session_manager import SessionManager
from dotenv import load_dotenv

load_dotenv()


app = FastAPI(
    title="Trade Opportunities API"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.state.limiter = RateLimiter()
app.state.sessions = SessionManager()

app.include_router(router)