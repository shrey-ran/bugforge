import os
import subprocess
from typing import Dict, List

class GithubIntegration:
    def __init__(self):
        self.use_mock = os.getenv("USE_MOCK_GITHUB", "true").lower() == "true"
        
    def create_pr(self, issue_key: str, file_changes: List[Dict[str, str]], commit_msg: str, pr_title: str, pr_body: str) -> str:
        """
        Automates creating a branch, committing code, and opening a PR via GH CLI.
        """
        branch_name = f"fix/{issue_key}"
        
        print(f"Starting GitHub PR process for branch: {branch_name}")
        
        if self.use_mock:
            print("[MOCK] Checkout new branch:", branch_name)
            for change in file_changes:
                print(f"[MOCK] Applied change to {change['file_path']}")
            
            print(f"[MOCK] Git commit: {commit_msg}")
            print(f"[MOCK] Push branch: {branch_name}")
            print(f"[MOCK] Open PR: {pr_title}")
            return f"https://github.com/mock-org/mock-repo/pull/1"
            
        # Real GH CLI Commands Implementation
        try:
            # Create and switch to new branch
            subprocess.run(["git", "checkout", "-b", branch_name], check=True)
            
            # Apply changes
            for change in file_changes:
                file_path = change['file_path']
                os.makedirs(os.path.dirname(file_path), exist_ok=True)
                with open(file_path, "w") as f:
                    f.write(change['content'])
                subprocess.run(["git", "add", file_path], check=True)
                
            # Commit and push
            subprocess.run(["git", "commit", "-m", commit_msg], check=True)
            subprocess.run(["git", "push", "origin", branch_name], check=True)
            
            # Open PR
            result = subprocess.run(
                ["gh", "pr", "create", "--title", pr_title, "--body", pr_body],
                capture_output=True, text=True, check=True
            )
            pr_url = result.stdout.strip()
            return pr_url
        except subprocess.CalledProcessError as e:
            print(f"GitHub Error: {e.stderr}")
            raise e
        finally:
            # Revert to main if real execution
            if not self.use_mock:
                subprocess.run(["git", "checkout", "main"], check=False)

github_integration = GithubIntegration()
