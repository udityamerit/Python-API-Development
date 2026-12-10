from fastapi import FastAPI, HTTPException, Path, Query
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

    raise HTTPException(status_code=404, detail='Patient not found ')

@app.get('/sort')
def sort_patients(sort_by:str=Query(..., description="sort on the basis of height, weight or bmi"), order:str=Query('asc', description='sort in asc or desc order')):
    valid_field = ['height', 'weight', 'bmi']
    field_mapping = {
        'height': 'height_cm',
        'weight': 'weight_kg',
        'bmi': 'bmi',
    }

    if sort_by not in valid_field:
        raise HTTPException(status_code=400, detail=f'Invalid field select from {valid_field}')

        
    if order not in ['asc', 'desc']:

        raise HTTPException(status_code=400, detail=f'Invalid order select between asc and desc')

    data = load_data()
    sort_order = True if order=='desc' else False
    sort_field = field_mapping[sort_by]
    sorted_data = sorted(data["patients"], key=lambda x: x[sort_field], reverse=sort_order)

    return sorted_data


