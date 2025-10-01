from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from routers import products, accounts, users

app = FastAPI()

app.include_router(products.router)
app.include_router(accounts.router)
app.include_router(users.router)
    