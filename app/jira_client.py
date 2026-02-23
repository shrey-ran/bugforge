import os

class JiraSyncClient:
    def __init__(self):
        self.use_mock = os.getenv("USE_MOCK_JIRA", "true").lower() == "true"
        
    def transition_ticket(self, issue_key: str, status: str):
        print(f"Syncing Jira Ticket {issue_key} to state: {status}")
        if self.use_mock:
            print(f"[MOCK] Jira API: POST /rest/api/2/issue/{issue_key}/transitions => {status}")
            return
            
        raise NotImplementedError("Real Jira API client not implemented")

jira_client = JiraSyncClient()
