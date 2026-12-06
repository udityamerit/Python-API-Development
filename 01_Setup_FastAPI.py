from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello():
    return {
        'message':'Hello Everyone'
    }

@app.get("/about")
def about():
    return {
        'message':'This section is contains only the part this course'
    }


## run this command in the terminal uvicorn 01_Setup_FastAPI:app --reload --port 8001