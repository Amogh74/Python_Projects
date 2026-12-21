#GET POST PUT DELETE in requests
import requests
from datetime import datetime
pixela_endpoint = "https://pixe.la/v1/users"
USERNAME = "amogh74"
TOKEN = "hjkh34h3jk4hj34h3jh4"
user_params = {
    "token" : TOKEN,#same as vid just in case this one gets lost
    "username" : USERNAME,
    "agreeTermsOfService" :"yes",
    "notMinor": "yes",

}
# response = requests.post(url=pixela_endpoint,json=user_params)  -->acc created so no need now
# print(response.text)


#We must authorize using HTTP Header
graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

graph_config = {
   "id" : "graph1",
    "name"  : "Cycling Graph",
    "unit" : "Km",
    "type" : "float",
    "color" : "sora",
}

headers  = {
    "X-USER-TOKEN" : TOKEN
}
'''        Graph Created              '''
# response = requests.post(url=graph_endpoint,json=graph_config,headers=headers)#Graph Created
# #https://pixe.la/v1/users/amogh74/graphs/graph1.html  --> graph link
# print(response.text)

today = datetime.now() # it is in 2020-07-24 'TIME' format , we cannot use this hence we need to use stringftime -->(read docs)

'''         Pixel Added             '''
newData_endpoint = "https://pixe.la/v1/users/amogh74/graphs/graph1"
newData_config = {
    # "date" : "20261221", #in yyyymmdd format
    "date" : today.strftime("%Y%m%d"),
    "quantity" : "12",
}



# response = requests.post(url=newData_endpoint,json=newData_config,headers=headers)
# print(response.text)


''' Using Put to Replace a data    '''
update_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/graph1/{today.strftime("%Y%m%d")}"
new_pixel_data = {
    "quantity" : "15.3"
}

# response = requests.put(url=update_endpoint,data=new_pixel_data)
# print(response.text)

today =  datetime(year=2026 , month =12 , day=20) #yesterdays date
''' Deleting a pixel using .delete '''
delete_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/graph1/{today.strftime("%Y%m%d")}"
response = requests.delete(url=delete_endpoint,headers=headers)
print(response.text)
