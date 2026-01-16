# 🐳 Python + Postgres: My Isolated Database Lab

This is a dedicated workspace I built to learn how Python interacts with SQL without cluttering up my actual Linux installation.

## Why I built it this way:

- Zero Pollution: I didn't want to install a heavy SQL server directly on my laptop.

- On-Demand SQL: The database only exists and uses resources when I run this workspace.

- Safe Experimentation: If I mess up the database configuration, I can just "wipe the container" and start over in seconds without breaking my computer.

## Tech Stack

- Python 3.12: The engine running my logic.

- PostgreSQL 16: A professional-grade SQL database running inside a Docker "bubble."

- Psycopg2: The bridge that lets Python talk to Postgres.

- Docker Compose: The remote control that turns the whole lab on and off.

## Things to remember:

1. To start the workspace
   Run this to start the Postgres database and prepare the Python environment.

```
   docker compose up -d
```

2. Run the Code
   Since Python is running inside the container (not on your laptop), you "jump" into the workspace to run your script:

```
docker exec -it py-workspace python main.py
```

3. Stop and Save
   Pauses everything. Your data stays safe inside the `db/data` folder.

```
docker compose stop
```

4. Total Shutdown
   Removes the containers but keeps the data.

```
docker compose down
```

5. Fresh Start (Data Loss!)

Use to wipe all user data and start from scratch

```
docker compose down -v
```

## Project Structure

```text
docker-sql-sandbox/
├── app/                 # Where Python logic lives (main.py, queries.py).
├── db/data/             # This is where Postgres actually stores the data (mapped from my laptop to the container).
└── docker-compose.yml   # The blueprint for the whole lab.
```
