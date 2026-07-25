"""The FastAPI application.

Run it with:

    uv run fastapi dev src/my_ml_project/api/main.py

Then open http://localhost:8000/docs to try it out.

This file builds the app and attaches the routes, and that's all it does.
The endpoints themselves live in routes.py.
"""

import logging

from fastapi import FastAPI

from my_ml_project.api.routes import router

# Configure logging once, here, so every prediction shows up in your terminal.
logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")

app = FastAPI(title="Churn Prediction Service")
app.include_router(router)
