from fastapi import FastAPI
from app.admin.routers import job as admin_job, job_detail, country, currency
from app.user.routers import job as user_job

app = FastAPI(title="Careers App")

# Admin routers
app.include_router(country.router)
app.include_router(currency.router)
app.include_router(admin_job.router)
app.include_router(job_detail.router)

# User routers
app.include_router(user_job.router)
