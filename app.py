import requests

URL = "https://v2.jokeapi.dev/joke/Any?safe-mode"

reponse = requests.get(URL, timeout = 10)
reponse.raise_for_status()
data = reponse.json()

if data["type"] == "single":
    print(data["joke"])
else:
    print(data["setup"])
    print(data["delivery"])
