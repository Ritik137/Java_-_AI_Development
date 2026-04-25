import requests

url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)


data = response.json()

for post in data:
 print("ID:", post["id"])
print("Title:", post["title"])
print("Body:", post["body"])
print("----------------------------")