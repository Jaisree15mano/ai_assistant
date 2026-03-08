import pandas as pd
from sklearn.ensemble import RandomForestClassifier

def predict_result(marks, attendance):

    # Simple training dataset
    data = {
        "marks":[30,40,50,60,70,80,90],
        "attendance":[40,50,60,70,80,90,95],
        "result":[0,0,1,1,1,2,2]
    }

    df = pd.DataFrame(data)

    X = df[["marks","attendance"]]
    y = df["result"]

    model = RandomForestClassifier()
    model.fit(X,y)

    prediction = model.predict([[marks,attendance]])[0]

    if prediction == 0:
        return "Fail Risk"
    elif prediction == 1:
        return "Average Performance"
    else:
        return "Excellent Performance"