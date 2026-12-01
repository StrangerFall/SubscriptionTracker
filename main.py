import bcrypt
import uvicorn
from fastapi import FastAPI

from api import sub_route
from api import user_route

app = FastAPI()
app.include_router(sub_route.router)
app.include_router(user_route.user_router)


def main():
    ...

if __name__ == '__main__':
    uvicorn.run("main:app", reload=True)