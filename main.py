from fastapi import FastAPI
from app.api.endpoints import root  # Import the new root.py router

app = FastAPI()

app.include_router(root.router)  # Include the router