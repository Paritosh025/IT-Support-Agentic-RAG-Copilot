# here we are using uvicorn to run the FastAPI application defined in app.main:app on localhost .....
import uvicorn

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8080, reload=True)