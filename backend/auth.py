from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta

# Password hashing tool
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT ki settings
SECRET_KEY = "hostelhub_secret_key_123"
ALGORITHM = "HS256"
EXPIRE_MINUTES = 60 * 24  # 24 ghante

# Password hash karo
def hash_password(password: str):
    return pwd_context.hash(password)

# Password check karo
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

# JWT Token banao
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# Token verify karo
def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None
