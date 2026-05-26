import requests
import json
print("=" * 30)
print("    Weather forecast")
print("=" * 30)
city = input("Enter the city name: ")
url = f"https://wttr.in/{city}?format=j1"
file = r"C:\Users\prade\Desktop\program\Python Project\weather.json"
try:
    getting = requests.get(url)

    if getting.status_code == 200:
        data = getting.json()
        if not data["current_condition"]:
            print("City not found")
        else:
            with open(file, "w") as f:
                json.dump(data, f, indent=4)

            current = data["current_condition"][0]
            print("=" * 30)
            print(f"    {city} Weather")
            print("=" * 30)
            print(f"Condition : {current['weatherDesc'][0]['value']}")
            print(f"Temp : {current['temp_C']}°C")
            print(f"Feels Like : {current['FeelsLikeC']}°C")
            print(f"Humidity : {current['humidity']}%")
            print(f"Wind : {current['windspeedKmph']} km/h")
            print("=" * 30)
    else:
        print(f"Error: {getting.status_code}")
except requests.exceptions.ConnectionError as e:
    print("Not internet available")
except Exception as e:
    print(f"Something went wrong: {e}")
