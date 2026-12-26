from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from core.database import Base, engine


app = FastAPI()

# @app.get("/")

#mount static files
app.mount("/static ", StaticFiles(directory="static"), name = "static")
#Create the database tables
Base.metadata.create_all(bind=engine)
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app" , reload = True) 