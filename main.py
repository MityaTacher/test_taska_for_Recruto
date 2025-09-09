import uvicorn
from fastapi import FastAPI
from fastapi.responses import PlainTextResponse


app = FastAPI(
    title="taska",
    description="This is a simple service for Recruto",
)


@app.get("/")
def hello(name: str, message: str = ""):
    name = name.strip()
    message = message.strip()
    message = f' {message}!' if message != "" else ""
    return PlainTextResponse(f"Hello, {name}!{message}")


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True, port=10000, host='0.0.0.0')

