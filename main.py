# from dotenv import load_dotenv
# load_dotenv()
# from fastapi import FastAPI
# from routers.mcq import router as mcq_router

# app = FastAPI()

# app.include_router(mcq_router)

# @app.get("/health")
# async def health():
#     return {"status": "ok"}


# @app.get("/")
# def root():
#     return {"message": "MCQ Ensemble API is running"}
from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.mcq import router as mcq_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3003"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(mcq_router)

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.get("/")
def root():
    return {"message": "MCQ Ensemble API is running"}