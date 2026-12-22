import os
import requests
from datetime import datetime
flag = 0

try:
    APP_ID = os.environ.get("APP_ID")
except KeyError:
    print("App Id is missing , Please Enter Your App id")
    flag = 1
try:
    APP_KEY = os.environ.get("APP_KEY") #x-app-key
except KeyError:
    print("App Key is Missing , Please Enter Your Key")
    flag  = 1

WEIGHT = 78
HEIGHT = 175
AGE = 20
GENDER = "male"

if flag == 0:
    Nutrition_Endpoint = "https://app.100daysofpython.dev/v1/nutrition/natural/exercise"
    sheety_Endpoint = "https://api.sheety.co/e765c172b9b88b45da5010a56fe96466/workoutTracking/workouts"

    headers = {
        "content-Type" : "application/json",
        "x-app-id" : APP_ID,
        "x-app-key": APP_KEY,
    }

    nutrition_params = {
        "query" : "ran for 30 minutes",
        "weight_kg" : WEIGHT,
        "height_cm" : HEIGHT,
        "age" : AGE,
        "gender" : GENDER,
    }
    response = requests.post(url=Nutrition_Endpoint,headers=headers,json=nutrition_params)
    result = response.json()

    Excersise_name = result["exercises"][0]["name"].title()
    Duration = result["exercises"][0]["duration_min"]
    Calorie = result["exercises"][0]["nf_calories"]
    date = datetime.now().strftime("%d/%m/%Y")
    now_time = datetime.now().strftime("%X")


    sheety_params = {
        "workout" : {
                "date": date,
                "time" :now_time,
                "exercise" :Excersise_name,
                "duration" : Duration,
                "calories" :Calorie,
        }
    }
    # #duration_min , nf_calories , excercise = name
    #i have used a bearer token which should be used like below and the header must be a parameter inside requests.post()
    #headers = {"Authorization": "Bearer MYREALLYLONGTOKENIGOT"}
    response2 = requests.post(url=sheety_Endpoint , json=sheety_params)
else:
    print("Restart The Program After Entering The misssing Keys")

