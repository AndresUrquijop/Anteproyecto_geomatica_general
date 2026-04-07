from sklearn.ensemble import RandomForestClassifier

def train(df):
    X = df[["B4", "B8", "NDVI"]]
    y = df["label"]

    model = RandomForestClassifier()
    model.fit(X, y)

    return model