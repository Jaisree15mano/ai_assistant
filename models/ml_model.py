from sklearn.ensemble import RandomForestClassifier

def train_model(df):

    X=df[["marks","attendance"]]

    y=[1 if (m>50 and a>75) else 0 for m,a in zip(df["marks"],df["attendance"])]

    model=RandomForestClassifier()

    model.fit(X,y)

    return model