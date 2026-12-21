from fastapi import FastAPI
from pydantic import BaseModel, Field
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

app = FastAPI()
iris = load_iris()
model = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=500)
)
model.fit(iris.data, iris.target)

class Flower(BaseModel):
    sepal_length: float = Field(gt=0, allow_inf_nan=False)
    sepal_width: float = Field(gt=0, allow_inf_nan=False)
    petal_length: float = Field(gt=0, allow_inf_nan=False)
    petal_width: float = Field(gt=0, allow_inf_nan=False)

class Prediction(BaseModel):
    species: str

@app.post("/predict", response_model=Prediction)
def predict(f: Flower):
    row = [f.sepal_length, f.sepal_width,
           f.petal_length, f.petal_width]
    index = int(model.predict([row])[0])
    return {"species": str(iris.target_names[index])}
