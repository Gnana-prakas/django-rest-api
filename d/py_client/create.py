import requests

endpoint="http://127.0.0.1:8000/api/products/create/"
response=requests.post(endpoint,json={"content":"yeah"})



print(response.status_code)
print(response.json())