from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_webhook():
    response = client.post(
        "/webhook/jira",
        json={
            "webhookEvent": "jira:issue_created",
            "issue": {
                "issue_key": "TEST-123",
                "summary": "This is a test bug",
                "description": "It crashes on launch"
            }
        }
    )
    assert response.status_code == 200
    print("Test passed! Response:", response.json())

if __name__ == "__main__":
    test_webhook()
