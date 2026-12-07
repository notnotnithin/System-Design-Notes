# Low Level Design (LLD) Notes

My study notes for **Low Level Design**: object-oriented design principles, design patterns and machine-coding problems. They follow the numbering of the *Unlock LLD & HLD* course, so a gap in the numbers (22, 40) means that number is not in the source. Code snippets are Java and come from the course repositories.

**Start here: [00_LLD_Index.md](00_LLD_Index.md)** (every topic in one table, tagged as pattern or problem).

## What is covered

**Principles:** SOLID ([01](01_SOLID_Principles_Notes.md)).

**Creational patterns:** Factory Method and Abstract Factory (05), Builder (23), Prototype and creational overview (27), Singleton (28), Object Pool (43).

**Structural patterns:** Decorator (04), Proxy (13), Composite (19), Adapter (20), Facade (25), Bridge (26), Flyweight (30), structural overview (32).

**Behavioural patterns:** Strategy (02), Observer (03), Chain of Responsibility (10), Null Object (15), State (16), Command (31), Iterator (33), Mediator (34), Visitor (36), MVC (37), Memento (38), Template Method (39), Interpreter (41).

**Machine-coding problems:** Parking Lot (06), Tic Tac Toe (07), Elevator (08), Car Rental (09), Snake and Ladder (11), HashMap internals (12), BookMyShow (14), ATM (17), Chess (18), Splitwise (21), Cricbuzz (24), Inventory / Order management (29), Coupon shopping cart (35), Payment Gateway (42), Meeting Scheduler (44).

## How each note is written

- Pattern notes explain each idea in **"In simple words"** first, then the technical detail and code. The machine-coding notes go straight through requirements, class design and code.
- Class diagrams are pre-rendered images in [diagrams/](diagrams), so they show up in any viewer (GitHub app, Obsidian, iPad) without Mermaid support.
- Each note has **Prev / Index / Next** links at the top and bottom.
- Plain markdown only, and links stay inside this folder, so the notes work on any platform.

## Suggested order

1. SOLID (01), then the patterns in number order.
2. Some problems are built around a pattern (Vending Machine is State, Undo / Redo is Command, File System is Composite), so read the pattern first and the problem second.
3. Practise the problems without looking at the code.
