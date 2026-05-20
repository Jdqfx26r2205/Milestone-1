import requests
import matplotlib.pyplot as plt

# API Key
api_key = "e69cbf2acbc3ba7e9d02d23b3fbe7b43"

# Function to fetch weather data
def get_weather(city):

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    response = requests.get(url)

    data = response.json()

    return data


# Function to display weather report
def display_weather(data, city):

    temp = data['main']['temp']

    weather = data['weather'][0]['main']

    wind = data['wind']['speed']

    humidity = data['main']['humidity']

    print("\n----- WEATHER REPORT -----")

    print("City:", city)

    print("Temperature:", temp, "°C")

    print("Weather Condition:", weather)

    print("Wind Speed:", wind, "km/h")

    print("Humidity:", humidity, "%")

    return temp, weather, wind, humidity


# Function for energy recommendation
def recommend_energy(temp, weather, wind):

    if weather == "Clear" and temp > 30:

        source = "Solar Energy"

        reason = "High sunlight available."

    elif wind > 10:

        source = "Wind Energy"

        reason = "Strong wind conditions detected."

    else:

        source = "Hydro Energy"

        reason = "Moderate environmental conditions."

    print("\n----- ENERGY RECOMMENDATION -----")

    print("Recommended Source:", source)

    print("Reason:", reason)

    return source, reason


# Function to save report
def save_report(city, temp, weather, wind, humidity, source, reason):

    file = open("weather_report.txt", "w")

    file.write("----- WEATHER REPORT -----\n")

    file.write(f"City: {city}\n")

    file.write(f"Temperature: {temp} °C\n")

    file.write(f"Weather: {weather}\n")

    file.write(f"Wind Speed: {wind} km/h\n")

    file.write(f"Humidity: {humidity}%\n\n")

    file.write("----- ENERGY RECOMMENDATION -----\n")

    file.write(f"Recommended Source: {source}\n")

    file.write(f"Reason: {reason}\n")

    file.close()

    print("\nWeather report saved successfully!")


# MAIN PROGRAM
city = input("Enter city name: ")

data = get_weather(city)

# Error Handling
if data["cod"] != 200:

    print("Error:", data["message"])

else:

    # Display weather
    temp, weather, wind, humidity = display_weather(data, city)

    # Recommendation
    source, reason = recommend_energy(temp, weather, wind)

    # Save report
    save_report(city, temp, weather, wind, humidity, source, reason)

    # Visualization Data
    labels = ["Temperature", "Humidity", "Wind Speed"]

    values = [temp, humidity, wind]

    # Bar Chart
    plt.bar(labels, values)

    plt.title("Weather Analysis")

    plt.ylabel("Values")

    plt.show()

    # Pie Chart
    plt.pie(values, labels=labels, autopct='%1.1f%%')

    plt.title("Weather Distribution Analysis")

    plt.show()
