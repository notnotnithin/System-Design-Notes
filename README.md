# System Design Notes

My study notes for **System Design**, written as plain markdown so they read the same in the GitHub app, Obsidian or any browser. Numbering follows the *Unlock LLD & HLD* course, so a gap in the numbers means that topic has no note yet.

| Folder | What it holds | Start here |
|---|---|---|
| [HLD](HLD) | High Level Design: scaling, caching, messaging, transactions, microservice patterns, security and case studies | [HLD/00_HLD_Index.md](HLD/00_HLD_Index.md) |
| [LLD](LLD) | Low Level Design: SOLID, design patterns and machine-coding problems (Java) | [LLD/00_LLD_Index.md](LLD/00_LLD_Index.md) |
| [Protocols](Protocols) | One short note per network protocol (HTTP, TCP, QUIC, DNS, BGP and more) | [Protocols/00_Protocols_Index.md](Protocols/00_Protocols_Index.md) |
| [Notes-Links](Notes-Links) | The list of source links the notes were built from | [Notes-Links/All_Links.md](Notes-Links/All_Links.md) |

## HLD

| Area | Topics |
|---|---|
| Fundamentals | Network protocols, CAP theorem, back-of-the-envelope estimation, SQL vs NoSQL, key-value DB, database indexing |
| Scaling and availability | Scale from zero to a million users, high availability, consistent hashing, load balancers, proxy vs reverse proxy, thundering herd |
| Caching and messaging | Distributed cache and caching strategies, distributed messaging queue |
| Consistency and transactions | Distributed transactions (2PC / 3PC / SAGA), concurrency control, two-phase locking, idempotent POST API, dual write problem |
| Microservice patterns | Design patterns, API gateway, service mesh, service discovery, client-side load balancer, bulkhead, retry, circuit breaker |
| Security | OAuth 2.0, symmetric and asymmetric encryption, JWT, common attacks, DNS |
| Case studies | URL shortener, WhatsApp chat app, rate limiter |

Short on time: 02 CAP, 05 Scale from zero, 06 Consistent hashing, 18 Load balancer, 19 Caching, 20 Distributed transactions, then the case studies (07, 11, 12). Numbers 13 and 31 have no note.

## LLD

- **Principles:** SOLID.
- **Creational:** Factory Method and Abstract Factory, Builder, Prototype, Singleton, Object Pool.
- **Structural:** Decorator, Proxy, Composite, Adapter, Facade, Bridge, Flyweight.
- **Behavioural:** Strategy, Observer, Chain of Responsibility, Null Object, State, Command, Iterator, Mediator, Visitor, MVC, Memento, Template Method, Interpreter.
- **Machine-coding problems:** Parking Lot, Tic Tac Toe, Elevator, Car Rental, Snake and Ladder, HashMap internals, BookMyShow, ATM, Chess, Splitwise, Cricbuzz, Inventory / Order management, Coupon shopping cart, Payment Gateway, Meeting Scheduler.

Read a pattern before the problem that uses it (Vending Machine is State, Undo / Redo is Command, File System is Composite). Numbers 22 and 40 have no note.

## How the notes are written

- Pattern and HLD notes explain each idea in **"In simple words"** first, then the technical detail. The LLD machine-coding notes go straight through requirements, class design and code.
- Diagrams are pre-rendered images in each folder's `diagrams/`, so no Mermaid support is needed.
- Each note has **Prev / Index / Next** links at the top and bottom.
- Links stay inside this repo, so everything works offline and on any platform.
