---
name: project-roadmap
description: Current development phase and next steps for myHealthPlan spec-driven workflow
metadata:
  type: project
---

Pilot: test spec-driven development with a minimal vertical slice — member login + landing page with either a claim intake form or a chat-with-AI-agent interface.

Phase sequence:
- 2026-06-06 (done): Feature definition (.feature files)
- 2026-06-07 (next): Design — architecture, wireframes, data models
- After design: Break design into agent implementation tasks
- Then: Implement the login + landing page pilot

**Why:** Validates the full spec-driven pipeline before scaling to the full platform. Login/landing is the smallest meaningful slice that exercises auth + core UX. [[feedback-spec-driven-dev]]

**How to apply:** When resuming work, check which phase is current before suggesting anything. Don't propose implementation details until design is signed off.
