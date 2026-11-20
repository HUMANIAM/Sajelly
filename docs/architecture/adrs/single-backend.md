# One backend with transactional and recording storage

**Status:** Proposed for engineer review.

**Context:** The [product principles](../../product_definition.md#4-product-principles) call for a simple, trustworthy experience. The earlier architecture already proposed Python, FastAPI, SQLModel, and a persistent database. Speech Entry needs concurrent review, atomic confirmed changes, durable audio, and recovery, but no independently deployed business services.

## Decision

Keep one Python/FastAPI backend with logical modules for access, speech, drafts, domain rules, confirmation, and persistence. Continue with SQLModel for relational mapping and choose PostgreSQL as the transactional store. A separate persistent volume stores original and correction recordings behind the backend's recording boundary.

Provider calls occur outside business transactions. Persist enough submission state to recover and explicitly retry interrupted work. This MVP does not require a message broker, a separate worker service, or provider-owned conversation memory.

The client receives structured draft and business outcomes alongside spoken-feedback availability. Its framework and detailed screen design are outside this backend decision.

## Alternatives and consequences

A collection of network services adds deployment and transaction coordination without an identified scaling need. SQLite is a viable smaller deployment, but PostgreSQL fits the existing separate-database boundary and makes concurrent transactional ownership explicit. The tradeoff is operating a database service rather than one local database file.

Storing all audio in database rows would simplify atomic ingestion but couples large recordings and indefinite retention to relational storage. A persistent recording volume keeps that growth separate. The application must therefore coordinate durable recording writes with their database manifests and recover interrupted ingestion; a temporary filesystem is insufficient.

Domain modules remain independently understandable within one process. Provider latency can still consume request capacity, so operation identities and recoverable status must survive a disconnected request. Splitting deployment later requires evidence of a concrete load or operational need.

## Review focus

Check that every confirmed business change fits one database transaction, every acknowledged recording has a durable discoverable reference, and no provider call holds business locks. This is a target deployment decision, not evidence of current implementation.

[Architecture](../README.md#2-system-boundary)
