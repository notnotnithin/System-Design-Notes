# High Level Design (HLD) Notes

My study notes for **High Level Design**: how large systems are put together, why each piece exists and what trade-offs it brings. They follow the numbering of the *Unlock LLD & HLD* course, so a gap in the numbers (13, 31) means that topic has no note yet.

**Start here: [00_HLD_Index.md](00_HLD_Index.md)** (every topic in one table).

## What is covered

| Area | Topics |
|---|---|
| Fundamentals | Network protocols, CAP theorem, back-of-the-envelope estimation, SQL vs NoSQL, key-value DB, database indexing |
| Scaling and availability | Scale from zero to a million users, high availability, consistent hashing, load balancers, proxy vs reverse proxy, thundering herd |
| Caching and messaging | Distributed cache and caching strategies, distributed messaging queue |
| Consistency and transactions | Distributed transactions (2PC / 3PC / SAGA), concurrency control, two-phase locking, idempotent POST API, dual write problem |
| Microservice patterns | Design patterns, API gateway (concepts and Spring Cloud Gateway), service mesh, service discovery, client-side load balancer, bulkhead, retry, circuit breaker |
| Security | OAuth 2.0, symmetric and asymmetric encryption, JWT, common attacks, DNS |
| Case studies | URL shortener, WhatsApp chat app, rate limiter |

## How each note is written

- Each note has **"In simple words"** explanations alongside the technical detail.
- Diagrams are pre-rendered images in [diagrams/](diagrams), so they show up in any viewer (GitHub app, Obsidian, iPad) without Mermaid support.
- Each note has **Prev / Index / Next** links at the top and bottom.
- Plain markdown only, and links stay inside this folder, so the notes work on any platform.

## Other folders

- [diagrams/](diagrams): the images used by the notes.
- `hover-notes-images/`, `hover-notes-transcripts/`: raw material the notes were built from.
- `Network-Protocols-AI.md`, `HLD-&-LLD-Overview-AI.md`: saved video pages for the playlist.

## Reading order

Go in numeric order for a first pass. If you are short on time: 02 CAP, 05 Scale from zero, 06 Consistent hashing, 18 Load balancer, 19 Caching, 20 Distributed transactions, then the case studies (07, 11, 12).
