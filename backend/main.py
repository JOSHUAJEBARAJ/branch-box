from fastapi import FastAPI,HTTPException,status,BackgroundTasks
from pydantic import BaseModel
import uuid 



app=FastAPI()
jobs= {}
class JobCreateRequest(BaseModel):
    repository: str 
    prompt: str 


@app.post("/jobs",status_code=status.HTTP_201_CREATED)
def create_job(job: JobCreateRequest,background_tasks: BackgroundTasks):
    uid = str(uuid.uuid4())

    job_record = {
        "id": uid,
        "repository": job.repository,
        "prompt": job.prompt,
        "status": "pending"

    }

    jobs[uid]=job_record

    background_tasks.add_task(run_job,uid)
    return job_record


@app.get("/jobs/{job_id}")
def get_job(job_id: str):
    job=jobs.get(job_id,None)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    return job

def run_job(job_id: str):
    jobs[job_id]["status"]="completed"

@app.get("/health")
def health():
    return {"status": "ok"}