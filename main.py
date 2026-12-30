from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def home():
    return {"app": "job-tracker-api", "applications_count": len(applications)}

class ApplicationCreate(BaseModel):
    company:str
    status:str

applications = {
    1 : {"company" : "Google", "status" : "Sent"},
    2 : {"company" : "Amazon", "status" : "Pending"}
}

@app.get("/applications/{application_id}")
def get_application(application_id : int):
    if application_id not in applications:
        raise HTTPException(status_code=404, detail="application not found")
    return applications[application_id]

@app.get("/applications")
def list_applications(status: str | None = None, company: str | None = None):
    applications_list = []
    for v in applications.values():
        status_ok = status is None or v["status"] == status
        company_ok = company is None or v["company"] == company
        if status_ok and company_ok:
            applications_list.append(v)
    return applications_list

@app.post("/applications")
def create_applications(application: ApplicationCreate):
    new_id =  max(applications) + 1
    applications[new_id] = application.model_dump()
    return {"id" : new_id, "application" : applications[new_id]}
