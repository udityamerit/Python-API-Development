from fastapi import FastAPI, Path
import json

app = FastAPI()

def load_data():
    with open('patients.json', 'r') as f:
        data = json.load(f)

    return data

@app.get("/")
def hello():
    return {
        "message":"Patient Management System API"
    }

@app.get("/about")
def about():
    return {
        "message":"A Fully Funcitional API to manage your patient records"
    }

@app.get("/view")
def view():
    data = load_data()

    return data

@app.get('/id/{patient_id}')
def view_patient(patient_id:str=Path(..., description='ID of the patient in the DB', example='P001')):
    # load all the data
    data = load_data()

    for patient in data["patients"]:
        if patient["id"] == patient_id:
            return patient

    return {"error":"patient not found"}



