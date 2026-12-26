# Data flow
```mermaid
flowchart LR
 CLI --> Installer --> Project
 CLI --> State --> Evidence
 CLI --> Runner --> Policy --> Workspace --> Checks --> Evidence
 Runner <--> Responses
```
Installer tracks generated content separately from edits. State binds acceptance to project snapshots. Runner treats model content as untrusted and stages changes before application. Operators own configuration, scope approval and integration. Use one writer per checkout.
