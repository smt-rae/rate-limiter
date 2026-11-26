from fastapi import Depends, FastAPI
from app.limiter import TokenBucketLimiter

app = FastAPI()
limiter = TokenBucketLimiter(capacity=5, refill_per_sec=1.0)

@app.get("/ping", dependencies=[Depends(limiter.dependency())])
def ping():
    return {"pong": True}