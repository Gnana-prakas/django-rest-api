import requests
endpoint="https://httpbin.org/anything"
response=requests.get(endpoint,data={"a":"b"})
print(response.json())
print(response.text)
print(response.status_code)