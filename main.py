from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def home():
    return{"message": "my first api is working"}