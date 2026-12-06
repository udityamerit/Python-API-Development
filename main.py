from fastapi import FastAPI 

app = FastAPI()

@app.get("/")
def hello():
    return {
        'message':'Hello world'
    }

@app.get('/about')
def about():
    return {
        'message':'Hi this is the course that i wnat to learn the fast api'
    }
