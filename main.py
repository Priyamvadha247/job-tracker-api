from fastapi import FastAPI, HTTPException

app = FastAPI()
@app.get("/")
def home():
    return {"app": "job-tracker-api", "applications_count": 0}

applications = {
    1 : {"company" : "Google", "status" : "Sent"},
    2 : {"company" : "Amazon", "status" : "Pending"}
}

@app.get("/applications/{application_id}")
def get_application(application_id : int):
    if application_id not in applications:
        raise HTTPException(status_code=404, detail="application not found")
    return applications[application_id]


