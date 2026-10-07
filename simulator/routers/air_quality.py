'''
Air quality sensor simulator
'''
from random import randint
from fastapi import APIRouter


router = APIRouter(
    prefix="/air_quality",
    tags=["air_quality"],
    responses={404: {"description": "Not found"}},
)

@router.get("/")
async def get_air_quality():
    return randint(10, 100)