# Information

This repo is a lightweight demo for simple ticketing queries. You'll find all query code in main.py. Feel free to tweak, extend, or improve it as you like.
UNLICENSED PROJECT

## Tickets Table

Documentation, constants, and usage guidance for the status and priority fields used by the public.tickets PostgreSQL table.

### Table schema
```sql
CREATE TABLE IF NOT EXISTS public.tickets (
  id BIGSERIAL PRIMARY KEY,
  subject TEXT NOT NULL,
  description TEXT,
  status SMALLINT NOT NULL DEFAULT 0 CHECK (status BETWEEN 0 AND 5),
  priority SMALLINT NOT NULL DEFAULT 3 CHECK (priority BETWEEN 1 AND 5),
  metadata JSONB DEFAULT '{}'::jsonb,
  is_deleted BOOLEAN NOT NULL DEFAULT FALSE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

---

### Status (status)

Type: SMALLINT
Default: 0
Constraint: CHECK (status BETWEEN 0 AND 5)
Purpose: Represents the lifecycle state of a ticket.

Recommended values:
- 0 — New: Ticket created and not yet processed.
- 1 — Open: Actively being worked on.
- 2 — Pending: Waiting for customer or third‑party response.
- 3 — Resolved: Work completed; awaiting verification/closure.
- 4 — Closed: Ticket closed and inactive.
- 5 — Reopened: Previously closed ticket reopened.

### Priority (priority)

Type: SMALLINT
Default: 3
Constraint: CHECK (priority BETWEEN 1 AND 5)
Purpose: Indicates urgency/impact for routing and SLAs.

Recommended mapping (lower number = higher urgency):
- 1 — Critical: System down / major business impact — immediate action.
- 2 — High: Significant impact — high urgency.
- 3 — Medium: Normal priority; standard SLA.
- 4 — Low: Minor impact; scheduled work.
- 5 — Very Low: Cosmetic / non‑urgent.

--- 

### TypeScript
```ts
export enum TicketStatus {
  New = 0,
  Open = 1,
  Pending = 2,
  Resolved = 3,
  Closed = 4,
  Reopened = 5,
}

export const TicketStatusLabel: Record<TicketStatus, string> = {
  [TicketStatus.New]: 'New',
  [TicketStatus.Open]: 'Open',
  [TicketStatus.Pending]: 'Pending',
  [TicketStatus.Resolved]: 'Resolved',
  [TicketStatus.Closed]: 'Closed',
  [TicketStatus.Reopened]: 'Reopened',
};

export enum TicketPriority {
  Critical = 1,
  High = 2,
  Medium = 3,
  Low = 4,
  VeryLow = 5,
}

export const TicketPriorityLabel: Record<TicketPriority, string> = {
  [TicketPriority.Critical]: 'Critical',
  [TicketPriority.High]: 'High',
  [TicketPriority.Medium]: 'Medium',
  [TicketPriority.Low]: 'Low',
  [TicketPriority.VeryLow]: 'Very Low',
};
```

---

### Python
```py
class TicketStatus:
    NEW = 0
    OPEN = 1
    PENDING = 2
    RESOLVED = 3
    CLOSED = 4
    REOPENED = 5

TICKET_STATUS_LABEL = {
    TicketStatus.NEW: 'New',
    TicketStatus.OPEN: 'Open',
    TicketStatus.PENDING: 'Pending',
    TicketStatus.RESOLVED: 'Resolved',
    TicketStatus.CLOSED: 'Closed',
    TicketStatus.REOPENED: 'Reopened',
}

class TicketPriority:
    CRITICAL = 1
    HIGH = 2
    MEDIUM = 3
    LOW = 4
    VERY_LOW = 5

TICKET_PRIORITY_LABEL = {
    TicketPriority.CRITICAL: 'Critical',
    TicketPriority.HIGH: 'High',
    TicketPriority.MEDIUM: 'Medium',
    TicketPriority.LOW: 'Low',
    TicketPriority.VERY_LOW: 'Very Low',
}
```

---

### Go
```go
package tickets

type Status int

const (
    StatusNew Status = iota
    StatusOpen
    StatusPending
    StatusResolved
    StatusClosed
    StatusReopened
)

var StatusLabel = map[Status]string{
    StatusNew:      "New",
    StatusOpen:     "Open",
    StatusPending:  "Pending",
    StatusResolved: "Resolved",
    StatusClosed:   "Closed",
    StatusReopened: "Reopened",
}

type Priority int

const (
    PriorityCritical Priority = 1
    PriorityHigh     Priority = 2
    PriorityMedium   Priority = 3
    PriorityLow      Priority = 4
    PriorityVeryLow  Priority = 5
)

var PriorityLabel = map[Priority]string{
    PriorityCritical: "Critical",
    PriorityHigh:     "High",
    PriorityMedium:   "Medium",
    PriorityLow:      "Low",
    PriorityVeryLow:  "Very Low",
}
```