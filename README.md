# LibraryDesk 📚

A library lending API built with FastAPI and PostgreSQL. Librarians manage books, members sign up, borrow, and return them, and the server enforces the lending rules.

**🌐 Live demo:** https://librarydesk.onrender.com
**📄 API docs:** https://librarydesk.onrender.com/docs

> Hosted on Render's free plan, so the first visit after a while can take about a minute to wake up.

![LibraryDesk book list](docs/screenshot.png)

## Features
- **Auth:** signup and login with JWT tokens, passwords hashed with Argon2
- **Roles:** members vs librarians (401 for not logged in, 403 for not allowed)
- **Books:** search, filters, and pagination; librarian-only create, edit (PATCH), and delete
- **Loans:** borrow and return with business rules:
  - max 3 active loans per member
  - 14-day loan period
  - ₹5 fine per late day
  - no double-borrowing the last copy
- **Migrations** with Alembic
- **22 automated tests** with pytest, using an in-memory test database
- **Small frontend** (HTML, CSS, JavaScript) served by the same app

## Design decisions
- **Row lock on borrow** (`SELECT ... FOR UPDATE`) so two users can't take the last copy at the same time
- **One transaction per borrow/return**, so the loan row and the copy count always change together
- **Router → service split**: endpoints stay thin, business rules live in `services/` and are tested on their own
- **Separate request/response schemas**, so password hashes never appear in API responses
- **`joinedload` on loan lists** to avoid the N+1 query problem
- **Business rules in settings** (loan days, borrow limit, fine per day), so changing a rule doesn't need a code change

## Tech stack
FastAPI · Pydantic · SQLAlchemy 2.0 · PostgreSQL (Neon) · Alembic · PyJWT · pwdlib (Argon2) · pytest · uv · Render

## API overview
| Method | Path | Who | What it does |
|---|---|---|---|
| GET | `/health` | Anyone | Is the server alive |
| POST | `/auth/signup` | Anyone | Create a member account |
| POST | `/auth/login` | Anyone | Email and password in, token out |
| GET | `/auth/me` | Logged in | Who am I |
| GET | `/books` | Anyone | List, search, filter, paginate |
| GET | `/books/{id}` | Anyone | One book |
| POST | `/books` | Librarian | Add a book |
| PATCH | `/books/{id}` | Librarian | Change title or author |
| DELETE | `/books/{id}` | Librarian | Remove a book (only if never borrowed) |
| POST | `/books/{id}/borrow` | Logged in | Borrow a book |
| POST | `/loans/{id}/return` | Owner or librarian | Return it, calculate the fine |
| GET | `/loans/me` | Logged in | My loans, newest first |
| GET | `/loans` | Librarian | All loans, filter `overdue=true` |

## Project structure
```
app/
  routers/    # HTTP endpoints (auth, books, loans)
  services/   # business rules (loan_service.py)
  models.py   # database tables
  schemas.py  # request and response shapes
  security.py # hashing and tokens
  deps.py     # dependencies (get_db, get_current_user, require_librarian)
  config.py   # settings read from the environment
migrations/   # Alembic migrations
static/       # small HTML/JS frontend
tests/        # pytest tests
```

## Run it locally
```bash
uv sync
# create a .env file with DATABASE_URL, SECRET_KEY, LIBRARIAN_PASSWORD
uv run alembic upgrade head
uv run python -m app.seed
uv run fastapi dev app/main.py
```
Then open http://127.0.0.1:8000 (website) or http://127.0.0.1:8000/docs (API).

## Run the tests
```bash
uv run pytest -v
```