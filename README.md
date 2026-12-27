# Data Engineering Journey

I'm Ayush, a BCA student learning data engineering from the basics, mostly on an Android phone.
This repo holds my practice code, lesson by lesson.

## Progress

| Stage | Status |
|---|---|
| Python foundations | ✅ Done |
| SQL fundamentals (lessons 1–5) | ✅ Done |
| SQL joins (lesson 6) | 🔄 In progress |
| Advanced SQL | ⏳ Next |
| Data modelling and warehousing | ⏳ Planned |
| Advanced Python (files, APIs, pandas) | ⏳ Planned |
| Linux and Bash | ⏳ Planned |
| Data engineering tools | ⏳ Planned |
| Portfolio projects and interview prep | ⏳ Planned |

## What's inside

### Python

| Lesson | Topic |
|---|---|
| [1](Python/Lesson1) | Loops and control flow |
| [2](Python/Lesson2) | Functions, parameters and scope |
| [3](Python/Lesson3) | Lists and slicing |
| [4](Python/Lesson4) | Tuples and unpacking |
| [5](Python/Lesson5) | Dictionaries, with an employee manager program |
| [6](Python/Lesson6) | Sets |
| [7](Python/Lesson7) | Strings |
| [8](Python/Lesson8) | File handling, with a notes app |
| [9](Python/Lesson9) | Exception handling |

### SQL (PostgreSQL)

| Lesson | Topic |
|---|---|
| [1](SQL/Lesson1) | First queries |
| [2](SQL/Lesson2) | Creating tables, insert, select, update, filtering |
| [3](SQL/Lesson3) | Delete, distinct, limit |
| [4](SQL/Lesson4) | Primary keys, foreign keys, constraints, identity columns |
| [5](SQL/Lesson5) | Aggregates, `GROUP BY`, `HAVING` |
| [6](SQL/Lesson6) | Three-table joins |

## Running the code

```bash
python Python/Lesson5/mini_project2.py
psql -d your_database -f SQL/Lesson6/three_table_joins.sql
```

Some SQL files create tables without `IF NOT EXISTS`, so use an empty practice database.
