import requests
from twilio.rest import Client

params = {
    "lat" : 28.538336,
    "lon" : -81.379234,
    "appid" : "f41b5a10c4c75fd8648521d72d8513d1",
    "cnt" : 4,
}
response = requests.get(url="https://api.openweathermap.org/data/2.5/forecast" , params=params)
response.raise_for_status()
# print(response.status_code)
weather_data = response.json()
flag =0
for hour_data in weather_data["list"]:
    id = hour_data["weather"][0]["id"] # we hae just written here weather_data["list"][i]["weather"][0]["id"] just wrote it seperately
    if(id<700):
        print("Bring Umberella")
        #THis DOesnt Allow Custom Messages on Trial Account , Damn you greedy company
        client = Client(ACC_SID,AUTH_TOKEN)
        message = client.messages.create(
            body="sms_order_confirmation",
            from_="+17372508034",
            to="+919148847542",
        )
        print(message.body)
        flag =1
        break

if flag == 0:
    print("Wow You Have a clear weather Today")
