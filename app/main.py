from fastapi import FastAPI

from app.api.user import router as user_router

app = FastAPI(
    title="JobRadar",
    description="AI-powered career gap analysis system",
    version="0.1.0",
)

app.include_router(user_router, prefix="/api/v1")


@app.get("/health")
async def health():
    return {"status": "ok"}
