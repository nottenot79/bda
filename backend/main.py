from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import config
from database.postgres import engine, Base
from routers import products, feedback, dashboard

app = FastAPI(title="Product Rating System API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(products.router)
app.include_router(feedback.router)
app.include_router(dashboard.router)


@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "Product Rating System API"}


@app.get("/")
def root():
    return {
        "message": "Welcome to Product Rating System API",
        "docs": "/docs",
        "health": "/health"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=config.app.host, port=config.app.port)
