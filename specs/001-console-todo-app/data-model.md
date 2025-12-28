# Data Model: Phase 1 Console Todo Application

## Task Entity

The Task entity represents a single todo item in the application.

### Fields

| Field | Type | Required | Constraints | Default |
|-------|------|----------|-------------|---------|
| id | int | Yes | Sequential integer starting from 1 | Auto-generated |
| title | str | Yes | Length 1-200 characters | N/A |
| description | str | No | Max 1000 characters | Empty string |
| completed | bool | Yes | Boolean value | False |
| created_at | datetime | Yes | ISO format timestamp | Current time |

### Validation Rules

- **Title**: Must be 1-200 characters (inclusive), cannot be empty or whitespace-only
- **Description**: Optional, if provided must be ≤1000 characters
- **ID**: Auto-incremented starting from 1, unique within the application session
- **Completed**: Boolean value, defaults to False when task is created
- **Created_at**: Automatically set to current timestamp when task is created

### State Transitions

```
[Incomplete] <-- Mark Incomplete -- [Complete]
     |                                   |
     +------ Add New Task -------+-------+
     |
     +------ Mark Complete ------+
```

### Lifecycle

1. **Creation**: Task is created with title, optional description, completed=False, auto-generated ID and current timestamp
2. **Active**: Task exists in the list, can be viewed, updated, marked complete/incomplete, or deleted
3. **Update**: Task properties (title, description) can be modified while preserving ID
4. **Status Change**: Task can transition between complete/incomplete states
5. **Deletion**: Task is removed from the list and can no longer be accessed