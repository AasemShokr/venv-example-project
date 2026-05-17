import requests

class JokeApp:
    def __init__(self) -> None:
        self.url: str = "http://www.official-joke-api.appspot.com"
    
    def get_random_joke(self) -> str | None:
        url: str = f"{self.url}/random_joke"
        response = requests.get(url)
        status_code = response.status_code
        # ------------------------
        if not status_code == 200:
            return None
        # ------------------------
        data = response.json()
        return data["setup"] + '\n' + data["punchline"]
    
    def get_random_jokes(self, count: int):
        url: str = f"{self.url}/jokes/random/{count}"
        response = requests.get(url)
        status_code = response.status_code
        # ------------------------
        if not status_code == 200:
            return None
        # ------------------------
        data = response.json()
        return data

app = JokeApp()
joke_count: int = 5

jokes = app.get_random_jokes(joke_count)

if not jokes:
    print ("Error: no jokes found")

for i in range(joke_count):
    joke = jokes[i]
    print(f"{joke["setup"]}\n{joke["punchline"]}\n---------")