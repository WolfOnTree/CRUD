import os
from dotenv import load_dotenv

from datetime import datetime, timedelta, timezone

from fastapi import HTTPException, status
from fastapi.security import HTTPBearer
from jose import jwt

load_dotenv()

bearer_scheme = HTTPBearer()
SECRET_KEY = os.getenv("SECRET_KEY")
if SECRET_KEY is None:
    raise RuntimeError("SECRET_KEY is not set")

algorithm = "HS256"

def create_jwt_token(user_id: int):
    payload = {
        "sub": str(user_id),
        "exp": datetime.now(timezone.utc) + timedelta(minutes=60)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=algorithm)

def validate_jwt_token(token):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[algorithm])
        return int(payload["sub"])
    except:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,)