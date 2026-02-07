from sklearn.ensemble import IsolationForest

def train_model(df, feature_cols):
    model = IsolationForest(
        n_estimators=100,
        contamination=0.05,
        random_state=42
    )
    model.fit(df[feature_cols])
    return model

def predict(model, df, feature_cols):
    df["ml_score"] = model.decision_function(df[feature_cols])
    df["ml_flag"] = model.predict(df[feature_cols])
    return df
