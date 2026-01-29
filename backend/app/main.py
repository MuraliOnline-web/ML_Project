from fastapi import FastAPI
from app.core.startup import load_resources
from app.api.routes import health, history, predict

app = FastAPI(title="Stock Price Prediction API")


#@app.on_event("startup")
def startup_event():
    load_resources()


app.include_router(health.router)
app.include_router(history.router)
app.include_router(predict.router)