'''
Temperature sensor simulator
'''
from random import randint
from fastapi import APIRouter

router = APIRouter(
    prefix="/temperature",
    tags=["temperature"],
    responses={404: {"description": "Not found"}},
)

@router.get("/")
async def read_temperature():
    '''
    Returns a random value to simulate a temperature sensor
    '''
    return randint(15, 25)
