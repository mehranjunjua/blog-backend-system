from fastapi import FastAPI
from database import engine, Base
from routes import auth, posts, categories

# create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Blog System", version="1.0")

# register all routers
app.include_router(auth.router)
app.include_router(posts.router)
app.include_router(categories.router)

@app.get("/")
def root():
    return {"message": "Blog API is running"}