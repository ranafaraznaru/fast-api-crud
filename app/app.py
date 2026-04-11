from fastapi import FastAPI
from app.routing import todo, auth
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
from app.config.app_config import getAppConfig

app = FastAPI()
load_dotenv()

# Include all routes here
app.include_router(todo.router ,prefix="/api/v1")
app.include_router(auth.router ,prefix="/api/v1")



@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    errors = {}
    for error in exc.errors():
        print(f"The error is: {error}")
        errors[error["loc"][-1]] = error["msg"]

    return JSONResponse(
        {"message": "Validation Error", "errors": errors}, status_code=400
    )    


@app.get("/{id}")
def root(id:int):
    return {"message": f"Hello, FastAPI with ID {id}"}

@app.get("/")
def root():
    config = getAppConfig()
    return {"message": "Hello, FastAPI", "app_name" : config.app_name, "database_url" : config.database_url, "app_env" : config.app_env}

