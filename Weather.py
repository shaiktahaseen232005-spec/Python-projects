import requests

def weather_fetcher():
    city = input("Enter city: ")
    api_key = "YOUR_API_KEY"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    res = requests.get(url).json()
    if res.get("cod") != 200:
        print("City not found!")
    else:
        print(f"{city} 🌡️ {res['main']['temp']}°C, {res['weather'][0]['description']}")

weather_fetcher()
