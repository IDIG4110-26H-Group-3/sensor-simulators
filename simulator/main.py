'''
Main file of sensor simulator API
'''
from fastapi import FastAPI

from .routers import temperature, air_quality


app = FastAPI()


app.include_router(temperature.router)
app.include_router(air_quality.router)

@app.get("/")
async def read_root():
    '''
    Default enpoint for the API

    returns message to check documentation
    '''
    return {"Message": "Check the /docs endpoint to see documentation"}

