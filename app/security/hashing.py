from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str):

    # convert to bytes
    password_bytes = password.encode("utf-8")

    # truncate to bcrypt limit
    password_bytes = password_bytes[:72]

    return pwd_context.hash(password_bytes)


def verify_password(plain_password: str, hashed_password: str):

    password_bytes = plain_password.encode("utf-8")[:72]

    return pwd_context.verify(password_bytes, hashed_password)