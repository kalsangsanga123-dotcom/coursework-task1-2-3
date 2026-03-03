# Task 3 Docker Setup (PostgreSQL)

This setup runs PostgreSQL in Docker and applies:
- `schema.sql` (table creation)
- `queries.sql` (sample inserts and queries)

## Prerequisites

- Docker
- Docker Compose (`docker compose`)

## Start Database

From repository root:

```bash
docker compose -f task3/docker-compose.yml up -d
```

This starts PostgreSQL with:
- Database: `clubdb`
- User: `clubuser`
- Password: `clubpass`
- Port: `5432`

On first startup (or after deleting the volume), Docker automatically runs:
1. `schema.sql`
2. `queries.sql`

## Open psql Shell

```bash
docker compose -f task3/docker-compose.yml exec postgres psql -U clubuser -d clubdb
```

## Re-run Queries Manually

```bash
docker compose -f task3/docker-compose.yml exec postgres psql -U clubuser -d clubdb -f /docker-entrypoint-initdb.d/02_queries.sql
```

## Stop Database

```bash
docker compose -f task3/docker-compose.yml down
```

## Stop and Remove Data (Fresh Start)

```bash
docker compose -f task3/docker-compose.yml down -v
```
