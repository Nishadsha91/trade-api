from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Security, HTTPException
import os

security = HTTPBearer()

def require_token(credentials: HTTPAuthorizationCredentials = Security(security)):
    token = credentials.credentials
    expected = os.getenv("SECRET_TOKEN")

    if not expected:
        raise HTTPException(status_code=500, detail="SECRET_TOKEN is not configured")

    if token != expected:
        raise HTTPException(status_code=401, detail="Invalid token")

    return token