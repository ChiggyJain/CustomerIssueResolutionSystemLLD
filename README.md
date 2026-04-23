# Customer Issue Resolution System (LLD)

A minimal Low Level Design (LLD) implementation of a **Customer Issue Resolution System**, aligned with the kind of scope commonly discussed in LLD interviews.

This project demonstrates how to design clean object-oriented components for:
- Creating customer issues
- Assigning issues to support agents by expertise
- Tracking status changes
- Resolving issues and recording agent history
- Supporting pluggable assignment strategy

## Problem Statement

Design a backend system for handling customer support issues where:
- Customers can raise issues for transactions
- Issues have type and status
- Agents have expertise in specific issue types
- System should assign issues to available matching agents
- If no matching agent is free, issue should go to waitlist
- Issue resolution should update agent workload/history

## Project Structure

```text
.
├── main.py
├── enums
│   ├── IssueStatus.py
│   └── IssueType.py
├── model
│   ├── Agent.py
│   └── Issue.py
├── repository
│   ├── AgentRepository.py
│   └── IssueRepository.py
├── service
│   ├── AgentService.py
│   ├── AssignmentService.py
│   └── IssueService.py
└── strategy
    └── assignment
        ├── AssignmentStrategy.py
        └── DefaultAssignmentStrategy.py
```

## Design Overview

### 1) Models
- `Issue`: Core issue data (`issueId`, transaction, type, customer email, status, assignedAgentId, resolution)
- `Agent`: Agent profile + capabilities (`expertise`, current assigned issue, waitlist, history)

### 2) Repositories (In-memory persistence)
- `IssueRepository`: Stores and fetches issues
- `AgentRepository`: Stores and fetches agents

### 3) Services
- `IssueService`
  - Create issue
  - Filter issues by `email/type/status`
  - Update issue status/resolution
  - Resolve issue and release agent
- `AgentService`
  - Add agent
  - View agent work history
- `AssignmentService`
  - Assign issue using strategy
  - If no available agent exists, move issue to matching agents' waitlist and mark as `WAITING`

### 4) Strategy Pattern
- `AssignmentStrategy` defines the assignment contract
- `DefaultAssignmentStrategy` implements first-available matching agent logic
- New strategies (round-robin, least-loaded, priority-based) can be added without changing `AssignmentService`

## Supported Functionalities

1. Create issue with UUID-based `issueId`
2. Add support agents with expertise set
3. Assign issue to available matching agent
4. Waitlist issue if all matching agents are busy
5. Query issues with filters:
   - by email
   - by issue type
   - by status
6. Update issue status and notes
7. Resolve issue and record in agent history

## Status and Type Enums

### `IssueStatus`
- `OPEN`
- `IN_PROGRESS`
- `WAITING`
- `RESOLVED`

### `IssueType`
- `PAYMENT_RELATED`
- `MUTUAL_FUND_RELATED`
- `GOLD_RELATED`
- `INSURANCE_RELATED`

## How to Run

### Prerequisites
- Python 3.10+ (works with modern Python 3.x)

### Run

```bash
python3 main.py
```

`main.py` runs a demo scenario:
1. Creates repositories/services
2. Raises sample issues
3. Registers sample agents
4. Assigns issues
5. Fetches issues by email/type
6. Updates and resolves one issue
7. Prints agent work history

## Typical Interview Talking Points

1. **Why Strategy Pattern?**  
   Assignment logic can evolve independently from service layer.

2. **Why separate repositories and services?**  
   Keeps business rules separate from data storage concerns.

3. **How to scale this design?**  
   Replace in-memory repositories with DB implementations; keep interfaces same.

4. **What about concurrency?**  
   Current implementation is single-process and not thread-safe. Locking/transactions would be needed in production.

5. **How to improve matching?**  
   Use workload-aware assignment (least active + shortest waitlist + SLA priority).

## Known Limitations (Current Scope)

- In-memory storage only
- No authentication/authorization
- No SLA or priority queueing
- Waitlist is populated but auto-reassignment from waitlist is not implemented
- No API layer (CLI/demo style execution via `main.py`)

## Possible Extensions

1. Add `PriorityAssignmentStrategy`
2. Auto-pull next issue from waitlist when agent gets free
3. Add persistence (PostgreSQL/MySQL + repository interfaces)
4. Add REST API layer (FastAPI/Flask)
5. Add metrics/dashboard (open vs waiting vs resolved trends)

## Conclusion

This project intentionally keeps the implementation minimal but interview-relevant.  
It covers essential LLD principles: modularity, extensibility, clear object responsibilities, and strategy-based behavior customization.
