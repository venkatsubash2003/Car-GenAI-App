from fastapi import FastAPI
from app.core.config import settings
from app.api.routes.health import router as health_router
from app.api.routes.recommend import router as recommend_router

app = FastAPI(title=settings.APP_NAME)

app.include_router(health_router, prefix=settings.API_V1_PREFIX)
app.include_router(recommend_router, prefix=settings.API_V1_PREFIX)


@app.get("/")
def root():
    return {"message": f"{settings.APP_NAME} is running"}