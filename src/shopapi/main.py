"""The HTTP API. Handlers stay thin; the logic QEDseal checks is in pricing.py."""

from fastapi import FastAPI, HTTPException

from shopapi.pricing import apply_discount

app = FastAPI(title="QEDseal demo shop")


@app.get("/quote")
def quote(price: int, percent: int = 0) -> dict[str, int]:
    try:
        total = apply_discount(price, percent)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e)) from e
    return {"price": price, "total": total}
