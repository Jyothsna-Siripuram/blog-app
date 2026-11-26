from tkinter import S

from fastapi import FastAPI, Request, HTTPException, status, Depends
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from typing import Annotated
from sqlalchemy import select
from sqlalchemy.orm import Session

import models
from database import Base, engine, get_db
from schemas import PostCreate, PostResponse, UserCreate, UserResponse

Base.metadata.create_all(bind=engine)

app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

app.mount("/media", StaticFiles(directory="media"), name="media")

posts: list[dict] = [
    {
        "id": 1,
        "author": "Jyothsna",
        "title": "corey schefer fast api",
        "content": "Fast Api Blog making tutorial is easy to learn",
        "date_posted": "August 20, 2026"
    },
    {
        "id": 2,
        "author": "Balakrishna",
        "title": "fast api http methods",
        "content": "Fast Api Blog making tutorial is easy to learn fast",
        "date_posted": "August 21, 2026"
    },
    {
        "id": 3,
        "author": "Hasvika",
        "title": "fast api path parameters",
        "content": "Fast Api Blog making tutorial is easy to learn fast",
        "date_posted": "August 26, 2026"
    }
]
@app.get("/", include_in_schema=False, name="home")
@app.get("/posts", include_in_schema=False, name="posts")
def home(request: Request):
    return templates.TemplateResponse(
        request,
        "home.html",
        {"posts": posts, "title": "Home"}
        )

@app.post("/posts/", response_model=PostResponse, status_code=status.HTTP_201_CREATED, name="create post")
def create_post(post: PostCreate):
    new_id = max(post['id'] for post in posts) + 1 if posts else 1
    new_post = {
        "id": new_id,
        "title": post.title,
        # "author": post.author,
        "content": post.content,
        "date_posted": "1st September, 2026"
    }
    posts.append(new_post)
    return new_post

@app.get("/posts/{post_id}", include_in_schema=False)
def post_page(request: Request, post_id: int):
    for post in posts:
        if post.get("id") == post_id:
            title = post['title'][:50]
            return templates.TemplateResponse(
                request,
                "post.html",
                {"post": post, "title": title}
            )
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found!")

@app.get("/api/posts", response_model=list[PostResponse], name="get posts")
def get_posts():
    return posts

@app.get("/api/posts/{post_id}", response_model=PostResponse, name="get specific post")
def get_post(post_id: int):
    for post in posts:
        if post.get("id") == post_id:
            return post
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found!")

@app.exception_handler(StarletteHTTPException)
def general_http_exception_handler(request: Request, exception: StarletteHTTPException):
    message = (
        exception.detail
        if exception.detail
        else "An error occurred. Please check your request and try again."
    )

    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code=exception.status_code,
            content={"detail": message},
        )

    return templates.TemplateResponse(
        request,
        "error.html",
        {
            "status_code": exception.status_code,
            "title": exception.status_code,
            "message": message,
        },
        status_code=exception.status_code,
    )


@app.exception_handler(RequestValidationError)
def validation_exception_handler(request: Request, exception: RequestValidationError):
    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content={"detail": exception.errors()},
        )

    return templates.TemplateResponse(
        request,
        "error.html",
        {
            "status_code": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "title": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "message": "Invalid request. Please check your input and try again.",
        },
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
    )