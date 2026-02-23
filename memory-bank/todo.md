# Todo Markdown File (todo.md)

Workflow: Plan → Implement → Run.

## Phase 1: Infrastructure & The Ingestion Bridge (Vertical Slice 1)
- [x] Setup GCP: Enable Vertex AI API and Developer Connect.
- [x] FastAPI Listener: Build /webhook/jira endpoint to ingest issue keys and summaries.
- [x] Database Init: Create bugs table in PostgreSQL to store ticket state (PENDING, ANALYZING, READY).
- [x] Verification: Trigger a test Jira webhook; verify the data appears in the DB logs.

## Phase 2: Codebase Indexing & Grounding (Vertical Slice 2)
- [x] Indexing: Execute gcloud gemini code-repository-indexes create for the private repo .
- [x] Grounding Service: Implement the Vertex AI RAG tool to fetch code snippets relevant to the Jira ticket description .
- [x] Verification: Query the agent: "@repo Find the export button implementation"; confirm file paths are correct.

## Phase 3: Synthesis & Automation Loop (Vertical Slice 3)
- [x] Code Synthesis: Build orchestration logic to feed Jira data + Grounded code into Gemini 1.5 Pro [Image 1].
- [x] GitHub Integration: Automate the creation of a feature branch (fix/JIRA-KEY), committing code, and opening a PR.
- [x] Verification: Pass a dummy bug description; verify a GitHub PR is opened automatically.

## Phase 4: Developer Review & Resolution (Vertical Slice 4)
- [x] Dashboard UI: Implement the Antigravity "Mission Control" dashboard using React/Tailwind.
- [x] Real-time Feed: Connect WebSockets to show the agent's progress to the developer.
- [x] Jira Sync: Automate ticket transition to "In Review" once the PR is opened .
- [x] Verification: Label a ticket in Jira → watch it move to "In Progress" → review PR on dashboard → merge.
