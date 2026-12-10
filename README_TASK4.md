# Yuva Internship Task 4 – Testing and Quality Assurance

This is an add-on package for the Task 3 repository `Yuva-Python-Internship-Task3`.

## Upload
Copy the `tests/` folder into the root of the Task 3 repository. Keep the existing `src/main.py` and `database/schema.sql` folders unchanged. Also upload `TEST_PLAN_AND_RESULTS.md` to the repository root.

## Run
From the repository root:
```bash
python -m unittest discover -s tests -v
```

The tests mock the database helper and check selected Python logic. They do not connect to MySQL. Complete the manual integration checklist in `TEST_PLAN_AND_RESULTS.md` on a computer with MySQL configured before claiming full testing.
