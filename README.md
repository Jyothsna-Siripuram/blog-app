# FastAPI Blog

A small blog application with a JSON API and server-rendered web pages, built with FastAPI and async SQLAlchemy.

## Features

- Create, read, update and delete users and posts through a REST API
- Web pages for all posts, a single post, and one user's posts
- Create, edit and delete posts from the browser
- JSON errors for API requests and an HTML error page for everything else

## Tech stack

| Area | Tools |
|---|---|
| Language | Python 3.14+ |
| Web framework | FastAPI |
| Database | SQLite with async SQLAlchemy 2 and aiosqlite |
| Validation | Pydantic |
| Frontend | Jinja2 templates, Bootstrap 5, JavaScript |
| Package manager | [uv](https://docs.astral.sh/uv/) |

## Getting started

You need [Git](https://git-scm.com/) and [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
git clone https://github.com/Jyothsna-Siripuram/blog-app.git
cd blog-app
uv sync
uv run fastapi dev main.py
```

Then open:

- Blog: http://127.0.0.1:8000
- Interactive API docs: http://127.0.0.1:8000/docs

The app creates an empty `blog.db` the first time it starts.

### Create the first user

The **New Post** button always posts as user 1, so a new database needs a user before it works. In the [API docs](http://127.0.0.1:8000/docs), open `POST /api/users`, choose **Try it out**, and send:

```json
{
  "username": "demo",
  "email": "demo@example.com"
}
```

## API

### Users

| Method | Path | Description |
|---|---|---|
| POST | `/api/users` | Create a user |
| GET | `/api/users/{user_id}` | Get a user |
| PATCH | `/api/users/{user_id}` | Update some of a user's fields |
| DELETE | `/api/users/{user_id}` | Delete a user and all their posts |
| GET | `/api/users/{user_id}/posts` | List a user's posts, newest first |

### Posts

| Method | Path | Description |
|---|---|---|
| GET | `/api/posts` | List all posts |
| POST | `/api/posts` | Create a post |
| GET | `/api/posts/{post_id}` | Get a post |
| PUT | `/api/posts/{post_id}` | Replace a post |
| PATCH | `/api/posts/{post_id}` | Update some of a post's fields |
| DELETE | `/api/posts/{post_id}` | Delete a post |

Common error codes: `400` for a username or email already in use, `404` when a user or post does not exist, and `422` for invalid input.

## Web pages

| Path | Page |
|---|---|
| `/` or `/posts` | All posts, newest first |
| `/posts/{post_id}` | A single post |
| `/users/{user_id}/posts` | One user's posts, newest first |

## Project structure

```text
main.py          App setup, web pages and error handlers
database.py      Database engine and session
models.py        User and Post database tables
schemas.py       Request and response models
routers/         API routes for users and posts
templates/       Jinja2 HTML pages
static/          CSS, JavaScript, icons and the default profile picture
media/           Profile pictures
src/             Package stub needed by the uv build
.claude/         Claude Code agent and skill for this project
```

## Current limitations

- There is no login yet. The Login and Register buttons are placeholders, and anyone who can reach the API can change any data.
- In the browser, new posts always belong to user 1, and the Edit and Delete buttons appear only on user 1's posts. Use the API for other users' posts.
- Profile pictures cannot be uploaded through the app.
- There are no database migrations. Changes to `models.py` do not update tables that already exist.
- There are no automated tests yet.

## Claude Code commands

| Command | What it does |
|---|---|
| `/review-and-commit` | Updates this README if needed, reviews the changes, then commits and pushes after approval |
