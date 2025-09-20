from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import UserInput
from schema.prediction_validation import PredictionResponse
from model.predict import predict_output, model, Model_version


app = FastAPI()


# Building endpoint
@app.get('/')
def get():

    return {"message":"Welcome the Insurance API"}

#Health check endpoint for cloud platform
@app.get('/health')
def health_check():
    
    return {
        "status": "OK",
        "version": Model_version,
        "model loaded": model is not None
        }

@app.post('/predict', response_model = PredictionResponse)
def predict(data: UserInput):

    user_input = {
        "age": data.age,
        "weight": data.weight,
        "height": data.height,
        "income_lpa": data.income_lpa,
        "smoker": data.smoker,
        "occupation": data.occupation,
        "bmi": data.bmi,
        "lifestyle_risk":data.lifestyle_risk
    }

    try:
        prediction = predict_output(user_input)

        return JSONResponse(status_code=200, content={"Response": prediction})
    except Exception as e:
        return JSONResponse(status_code = 500, content = str(e))

