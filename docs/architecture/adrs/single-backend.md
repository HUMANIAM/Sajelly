# One backend with transactional and recording storage

**Status:** Proposed target architecture; storage design deferred.

**Context:** Sajelly needs a simple deployment with atomic financial writes and recoverable recordings. There is no demonstrated need for independently deployed business services.

## Decision

Use one Python/FastAPI backend. Use SQLite for relational storage and a persistent filesystem for recording objects. Keep interaction state separate from confirmed financial records. Provider calls stay outside financial transactions.

## Rationale and consequences

A single backend avoids unnecessary network and deployment coordination. A separate recording store avoids growing the relational database with audio blobs but requires consistent recording references and coordinated recovery. A local SQLite file does not require a separate database server.

Storage and recovery details will be reviewed with the storage component.

[System views](../README.md)
