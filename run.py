import uvicorn
from fastapi import FastAPI
from app.core.config import config
from app.modules.auth.routes import auth

app = FastAPI(
    title="CMS Backend",
    description="Backend API для CMS системы",
    version="1.0.0"
)

app.include_router(auth, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "CMS Backend API работает!"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(
        "run:app", 
        host=config.HOST, 
        port=config.PORT, 
        reload=config.RELOAD
    )
