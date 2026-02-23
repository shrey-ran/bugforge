from app.synthesis import orchestrator

def verify_synthesis_loop():
    print("Testing Vertical Slice 3: Synthesis & Automation Loop")
    
    dummy_issue_key = "JIRA-999"
    dummy_summary = "Export button doesn't download file"
    dummy_desc = "When I click the export button, nothing happens. It should generate a CSV."
    
    pr_url = orchestrator.synthesize_and_pr(
        issue_key=dummy_issue_key,
        summary=dummy_summary,
        description=dummy_desc
    )
    
    assert pr_url == "https://github.com/mock-org/mock-repo/pull/1", "PR URL assertion failed"
    print("\n[SUCCESS] Synthesis & GitHub Loop Verification Passed.")
    print(f"Mock PR automatically opened at: {pr_url}")

if __name__ == "__main__":
    verify_synthesis_loop()
