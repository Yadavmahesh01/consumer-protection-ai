# from fastapi import FastAPI

# from app.routers.chat import router as chat_router


# app = FastAPI(
#     title="Legal AI Assistant",
#     description="AI-powered legal chatbot using LangChain and RAG",
#     version="1.0"
# )


# app.include_router(chat_router)

# from fastapi import FastAPI
# from app.services.database import init_db
# from app.routers.chat import router as chat_router

# app=FastAPI()

# init_db()



from fastapi import FastAPI
from app.routers import auth
from app.routers.chat import router as chat_router

app = FastAPI()

# app.include_router(chat_router)
app.include_router(chat_router)
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])

