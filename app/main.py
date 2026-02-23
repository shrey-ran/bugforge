from fastapi import FastAPI, Depends, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import Optional
from sqlalchemy.orm import Session
from .database import get_db, init_db, BugTicket

app = FastAPI(title="Jira-to-Code Agentic Bridge")

@app.on_event("startup")
def on_startup():
    init_db()

class JiraIssue(BaseModel):
    issue_key: str
    summary: str
    description: Optional[str] = None

class JiraWebhookPayload(BaseModel):
    issue: JiraIssue
    webhookEvent: str

@app.post("/webhook/jira")
async def handle_jira_webhook(payload: JiraWebhookPayload, db: Session = Depends(get_db)):
    print(f"Received webhook for issue: {payload.issue.issue_key} - {payload.issue.summary}")
    
    # Store in database
    existing_ticket = db.query(BugTicket).filter(BugTicket.issue_key == payload.issue.issue_key).first()
    if not existing_ticket:
        new_ticket = BugTicket(
            issue_key=payload.issue.issue_key,
            summary=payload.issue.summary,
            description=payload.issue.description,
            state="PENDING"
        )
        db.add(new_ticket)
        db.commit()
        db.refresh(new_ticket)
        print(f"Ticket {new_ticket.issue_key} stored in DB with state {new_ticket.state}")
    
    return {"status": "success", "issue_key": payload.issue.issue_key}

@app.get("/health")
def health_check():
    return {"status": "ok"}

