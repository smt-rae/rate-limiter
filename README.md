# Rate Limiter

A token-bucket rate limiter for FastAPI, built as a drop-in dependency. Each client gets a bucket of tokens that refills at a steady rate. When the bucket is empty, requests get a `429` with a `Retry-After` header.

## Features

- Token-bucket algorithm with configurable capacity and refill rate
- Per-client limits, keyed by IP address
- Standard `429 Too Many Requests` response with `Retry-After`
- Thread-safe, with an injectable clock so tests are fast and deterministic

## Setup

```bash
git clone https://github.com/your-username/rate-limiter.git
cd rate-limiter
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Usage

```python
from fastapi import Depends, FastAPI
from app.limiter import TokenBucketLimiter

app = FastAPI()
limiter = TokenBucketLimiter(capacity=5, refill_per_sec=1)

@app.get("/ping", dependencies=[Depends(limiter.dependency())])
def ping():
    return {"pong": True}
```

This allows a burst of 5 requests, then 1 request per second after that.

## Tests

```bash
pytest
```

## Limitations

Buckets are stored in memory, so limits are per process and reset on restart. For multiple workers or servers, you would need a shared store such as Redis.