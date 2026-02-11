import os
import joblib
import json
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from data_preprocessing import load_and_preprocess

TRAIN_PATH = "../data/KDDTrain+.txt"
TEST_PATH = "../data/KDDTest+.txt"


train_df, test_df = load_and_preprocess(TRAIN_PATH, TEST_PATH)

X_train = train_df.drop(["label", "difficulty"], axis=1)
y_train = train_df["label"]

X_test = test_df.drop(["label", "difficulty"], axis=1)
y_test = test_df["label"]

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%")

# Ensure model directory exists (relative to project root)
os.makedirs("../model", exist_ok=True)

with open("../model/feature_columns.json", "w") as f:
    json.dump(list(X_train.columns), f)

joblib.dump(model, "../model/ids_model.pkl")

