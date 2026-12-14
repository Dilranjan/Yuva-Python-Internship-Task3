# Task 5 – Deployment and Production

## Project
Advanced Student Management System (Python + MySQL console application).

## Deployment approach
This project is a command-line application, not a public website. The supplied Docker setup provides a repeatable container environment for the Python application and a MySQL database. It is a deployment configuration template; it is not evidence that the application has already been deployed to a public production server.

## Files in this add-on
- `Dockerfile` – packages the Python application.
- `docker-compose.yml` – defines the application and MySQL services.
- `.env.example` – documents required environment variables without real credentials.
- `.dockerignore` – excludes local and sensitive files from the image.
- `PRODUCTION_CHECKLIST.md` – pre-release and release checks.
- `MONITORING_AND_BACKUP.md` – operational monitoring and backup plan.

## Expected existing repository structure
The existing Task 3 repository should contain:
- `src/main.py`
- `database/schema.sql`
- `requirements.txt`

The Docker configuration assumes `requirements.txt` installs `mysql-connector-python` and that the application reads database settings from environment variables. If the current Task 3 code uses hard-coded connection settings, update it before attempting deployment. Do not paste passwords into source code.

## Configuration
1. Copy `.env.example` to `.env`.
2. Set a strong `DB_PASSWORD`.
3. Add `MYSQL_ROOT_PASSWORD` to `.env` with a separate strong value.
4. Ensure `.env` is excluded from Git.
5. Review the database name, user, and connection settings in the application.

## Local container deployment (requires a computer with Docker)
Run `docker compose up --build`. The database schema is initialized when the MySQL data volume is first created. To stop the services, run `docker compose down`. Do not delete the persistent volume unless you intentionally want to remove its database data.

## Staging before production
Use a separate staging database and non-production credentials. Verify student creation, search, update, deletion, attendance, marks, and fee operations. Test invalid input and database-unavailable behavior. Record actual results before approving release.

## Production deployment
Choose a managed server or container host that supports Docker and persistent storage. Configure secrets through the host's secret/environment settings, restrict database network access, enable TLS for any remote database connection, and retain backups outside the application container. A console application may be run by an authorized operator or scheduled job; it does not automatically become a browser-accessible website.

## Current verification status
This package has been prepared as deployment documentation and configuration. It has not been run in Docker, connected to a live MySQL server, or deployed to a public host. Mark deployment and live production checks as **Not Run** until they are actually completed.
