from datetime import datetime, timedelta

from fastapi import HTTPException, status
from fastapi.security import HTTPBearer
from jose import jwt


bearer_scheme = HTTPBearer()
Secret_key = "s/%]r@6r}/$cDX6"
algorithm = "HS256"

def create_jwt_token(user_id: int):
    payload = {
        "sub": str(user_id),
        "exp": datetime.utcnow() + timedelta(minutes=60)
    }
    return jwt.encode(payload, Secret_key, algorithm=algorithm)

def validate_jwt_token(token):
    try:
        payload = jwt.decode(token, Secret_key, algorithms=[algorithm])
        return int(payload["sub"])
    except:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,)