from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base
from datetime import datetime

DATABASE_URL = "sqlite:///./users.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()


# ---------------- USER TABLE ----------------

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True)
    password = Column(String)


# ---------------- CHAT TABLE ----------------

class ChatHistory(Base):
    __tablename__ = "chat_history"

    id = Column(Integer, primary_key=True, index=True)
    user_email = Column(String)
    question = Column(String)
    answer = Column(String)
    time = Column(String)


Base.metadata.create_all(bind=engine)


# ---------------- SAVE CHAT FUNCTION ----------------

def save_chat(user_email, question, answer):

    db = SessionLocal()

    chat = ChatHistory(
        user_email=user_email,
        question=question,
        answer=answer,
        time=str(datetime.now())
    )

    db.add(chat)
    db.commit()
    db.close()