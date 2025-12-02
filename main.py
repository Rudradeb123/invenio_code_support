from fastapi import FastAPI
from app.core.config import settings
from app.api.v1 import auth, company


app = FastAPI(title=settings.PROJECT_NAME)

# Register All Routers Here
app.include_router(auth.router, prefix=settings.API_V1_STR +
                   "/auth", tags=["Auth"])
app.include_router(company.router, prefix=settings.API_V1_STR +
                   "/v1/datamanagement/company", tags=["Company"])

