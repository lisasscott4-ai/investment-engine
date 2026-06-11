from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "New workspace is running 🚀"}
git init
git add .
git commit -m "Initial backend setup"
