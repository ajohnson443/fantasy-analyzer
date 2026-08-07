from app import models  # noqa: F401 registers models on Base
from app.models.db import Base, engine

Base.metadata.create_all(bind=engine)
print("Database initialized.")
