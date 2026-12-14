# Production Readiness Checklist

## Preparation
- [ ] Confirm Python and dependency versions.
- [ ] Confirm the database schema matches the application.
- [ ] Read database credentials from environment variables.
- [ ] Use a dedicated database user with only required permissions.
- [ ] Keep `.env`, passwords, and private keys out of Git.
- [ ] Validate all user input and handle database errors safely.
- [ ] Review logs to ensure passwords and personal data are not printed.

## Staging
- [ ] Build the container successfully.
- [ ] Start MySQL and wait for its health check.
- [ ] Confirm schema initialization.
- [ ] Test add, view, search, update, and delete student operations.
- [ ] Test attendance, marks, and fee workflows.
- [ ] Test invalid IDs, invalid dates, duplicate records, and unavailable database.
- [ ] Record each test as Pass, Fail, or Not Run.

## Production release
- [ ] Use production-only credentials and a separate database.
- [ ] Restrict inbound network access.
- [ ] Enable encrypted connections where traffic crosses an untrusted network.
- [ ] Configure persistent database storage.
- [ ] Create and verify a backup before release.
- [ ] Define a rollback procedure.
- [ ] Confirm an owner for monitoring and incident response.

## Release status
No items should be marked complete merely because this checklist exists. Record evidence and date for each completed check.
