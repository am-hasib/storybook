from typing import Optional
from fastapi import FastAPI, Response, status, HTTPException
from fastapi.params import Body
from pydantic import BaseModel
from random import randrange

app = FastAPI()
new_line = "\n"


class Post(BaseModel):
    title: str
    content: str
    is_published: bool = True
    rating: Optional[float] = None


my_posts = [
    {"title": "This is title of post 1", "content": "this content of post 1", "id": 1},
    {"title": "This is title of post 2", "content": "this content of post 2", "id": 2},
]


def find_post(id: int):
    for post in my_posts:
        if post["id"] == (id):
            return post


def find_index_by_id(id):
    for i, p in enumerate(my_posts):
        if p["id"] == id:
            return i


@app.get("/posts", status_code=status.HTTP_200_OK)
async def get_all_post():
    return {"data": my_posts}


@app.post("/posts", status_code=status.HTTP_201_CREATED)
async def create_post(payload: Post):
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Something Wrong With the post Creation",
        )
    post_dict = payload.model_dump()
    post_dict["id"] = randrange(1, 10000000)
    my_posts.append(post_dict)
    return {"data": post_dict}


@app.get("/posts/latest")
def get_latest():
    latest_post = my_posts[len(my_posts) - 1]
    return {"data": latest_post}


@app.get("/posts/{id}")
async def get_post(id: int, response: Response):
    post = find_post(id)
    # message_code = response.status_code = 404
    if not post:
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {"message": "Post was not in the list", "Status": message_code}
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post was not in the list",
        )
    return {"data": post}


@app.delete("/posts/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_post(post_id: int):
    index = find_index_by_id(post_id)
    if index is None:
        raise HTTPException(status_code=404, detail="Post Not Found")
    delete_post = my_posts.pop(index)
    return delete_post


@app.put("/posts/{post_id}")
async def update_post(post_id: int, post: Post):
    index = find_index_by_id(post_id)
    if index is None:
        raise HTTPException(
            status_code=status.HTTP_204_CREATED, detail="Post Not Found"
        )
    post_dict = post.model_dump()
    post_dict["id"] = post_id
    my_posts[index] = post_dict
    return {"data": post_dict}
