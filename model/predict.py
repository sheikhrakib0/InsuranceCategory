import pickle
import pandas as pd

# importing model
with open("model/model.pkl", 'rb') as f:
    model = pickle.load(f)

# Model version(model version will come from mlflow)
Model_version = "1.1.0"

class_levels = model.classes_.tolist()

def predict_output(user_in:dict):

    input_df = pd.DataFrame([user_in])
    output = model.predict(input_df)[0]

    # getting the probabilities of all classes
    probabilities = model.predict_proba(input_df)[0]
    confidence = max(probabilities)

    #creating mapping for each class
    class_prob = dict(zip(class_levels, map(lambda p:round(p,4), probabilities)))

    return {
        "predicted_category": output,
        "confidence": round(confidence, 4),
        "class_probabilities":class_prob
    }
