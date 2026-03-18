from passlib.context import CryptContext
from fastapi import HTTPException
from jose import jwt
from datetime import datetime, timedelta
import re


# -------------------------
# Password Hashing Config
# -------------------------
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

BCRYPT_MAX_LENGTH = 72


# -------------------------
# JWT Config
# -------------------------
SECRET_KEY = "secretkey123"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


# -------------------------
# Password Validation
# -------------------------
def validate_password(password: str):

    if len(password.encode("utf-8")) > BCRYPT_MAX_LENGTH:
        raise HTTPException(
            status_code=400,
            detail="Password must be 72 characters or fewer."
        )

    if len(password) < 8:
        raise HTTPException(
            status_code=400,
            detail="Password must be at least 8 characters long."
        )

    if not re.search(r"[A-Z]", password):
        raise HTTPException(
            status_code=400,
            detail="Password must contain at least one uppercase letter."
        )

    if not re.search(r"[0-9]", password):
        raise HTTPException(
            status_code=400,
            detail="Password must contain at least one number."
        )


# -------------------------
# Hash Password
# -------------------------
def hash_password(password: str):

    validate_password(password)

    return pwd_context.hash(password)


# -------------------------
# Verify Password
# -------------------------
def verify_password(plain_password: str, hashed_password: str):

    # DO NOT validate here
    return pwd_context.verify(plain_password, hashed_password)


# -------------------------
# Create JWT Token
# -------------------------
def create_access_token(data: dict):

    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    return encoded_jwt