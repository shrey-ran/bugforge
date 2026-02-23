# Design Document

Goal: Visualize the "Mission Control" for Layer 2 Developer Action.

## 2.1 Interface: Google Antigravity "Mission Control"
Manager View: A control center for orchestrating multiple agents. In this view, the developer acts as an architect supervising parallel "Layer 1" tasks (e.g., fixing five bugs at once).

Editor View: A traditional IDE surface for surgical "Layer 2" code reviews and terminal execution.

## 2.2 Component Breakdown (Inspired by "PullZen")
| Component | Functionality | Design Reference |
| --- | --- | --- |
| Incident Feed | List of pending bug tickets from Jira. | GitHub Inbox |
| Grounded Diff | Side-by-side view of current bug logic vs. AI fix. | GitHub PR Details |
| Verifiable Artifacts | Agent-generated plans, browser recordings of tests, and logs. | Antigravity Artifacts |
| Status Indicators | Real-time badges: "Grounding," "Synthesizing," "Testing." | Job Tracking Modal |

## 2.3 UI/UX Specifications
JSON Design System: Extract styling (colors, typography) from a Dribbble reference to ensure a professional corporate aesthetic.

Surgical Editing: Use "Stage-wise" precision to allow developers to highlight and request changes to specific UI elements without breaking the entire PR.
