# Computing Coursework Repository

This repository contains the practical support files for three coursework tasks:

- **Task 1:** Secure data exchange with encoding formats and protocol integration
- **Task 2:** Classroom seating arrangement problem (P vs NP, brute force, and heuristic)
- **Task 3:** College club membership management (normalisation, ER diagram, and SQL)

## Folder Guide

### task1
Contains a Python demonstration of:
- Base64 encoding/decoding
- Hex encoding
- URL encoding
- A simple example showing why encoding is not encryption

Also includes a text diagram showing Base64 in MIME/SMTP/TLS transmission.

### task2
Contains a Python solver that:
- Checks whether a seating plan is valid
- Solves the problem using brute force
- Attempts a heuristic-based solution

### task3
Contains:
- SQL schema for the normalised database
- Example insert/select/join queries
- ER diagram in text form
- Docker setup for PostgreSQL execution

## How to Use

1. Run Python files with Python 3:
   - `python task1/encoding_demo.py`
   - `python task2/seating_solver.py`

2. Run SQL scripts in SQLite, MySQL, or PostgreSQL with small syntax adjustments if needed.
   - Docker option (recommended for Task 3):
   - `docker compose -f task3/docker-compose.yml up -d`
   - `docker compose -f task3/docker-compose.yml exec postgres psql -U clubuser -d clubdb`
   - See `task3/README.md` for full instructions.

3. Read the `.md` files for diagrams and explanation.

## Purpose

These files support the written report by showing:
- Practical encoding transformations
- A working algorithmic model
- A normalised relational schema and example queries
