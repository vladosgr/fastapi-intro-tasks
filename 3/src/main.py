from typing import Optional

from fastapi import FastAPI

app = FastAPI()

# BEGIN (write your solution here)
@app.get("/square")
def square(number: Optional[int] = None):
    if number is None:
        return {"number": None, "square": None}
    return {"number": number, "square": number * number}
# END
