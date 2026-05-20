import streamlit as st
import requests
import matplotlib.pyplot as plt
import pandas as pd

# API Key
api_key = "e69cbf2acbc3ba7e9d02d23b3fbe7b43"

# Title
st.title("Weather-Based Renewable Energy Advisor")

# User Input
city = st.text_input("Enter City Name")

# If city entered
if city:

    # API URL
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    # Fetch data
    response = requests.get(url)

    data = response.json()

    # Error handling
    if data["cod"] != 200:

        st.error("City not found!")

    else:

        # Extract values
        temp = data['main']['temp']

        weather = data['weather'][0]['main']

        wind = data['wind']['speed']

        humidity = data['main']['humidity']

        pressure = data['main']['pressure']

        # Weather Icon
        icon = data['weather'][0]['icon']

        icon_url = f"http://openweathermap.org/img/wn/{icon}@2x.png"

        # Selected City
        st.success(f"Selected City: {city}")

        # Weather Report
        st.subheader("Weather Report")

        st.image(icon_url, width=120)

        st.write(f"Temperature: {temp} °C")

        st.write(f"Weather Condition: {weather}")

        st.write(f"Wind Speed: {wind} km/h")

        st.write(f"Humidity: {humidity}%")

        st.write(f"Pressure: {pressure} hPa")

        # Energy Recommendation
        st.subheader("Renewable Energy Recommendation")

        if weather == "Clear" and temp > 30:

            recommendation = "Solar Energy"

            reason = "High sunlight available."

        elif wind > 10:

            recommendation = "Wind Energy"

            reason = "Strong wind conditions detected."

        else:

            recommendation = "Hydro Energy"

            reason = "Moderate environmental conditions."

        st.success(f"Recommended Source: {recommendation}")

        st.write(f"Reason: {reason}")

        # DataFrame for charts
        weather_data = pd.DataFrame({

            "Parameter": [

                "Temperature",

                "Humidity",

                "Wind Speed",

                "Pressure"

            ],

            "Values": [

                temp,

                humidity,

                wind,

                pressure

            ]

        })

        # Bar Chart
        st.subheader("Bar Chart Analysis")

        fig, ax = plt.subplots()

        ax.bar(

            weather_data["Parameter"],

            weather_data["Values"]

        )

        ax.set_ylabel("Values")

        ax.set_title("Weather Analysis")

        st.pyplot(fig)

        # Pie Chart
        st.subheader("Pie Chart Analysis")

        fig2, ax2 = plt.subplots()

        ax2.pie(

            weather_data["Values"],

            labels=weather_data["Parameter"],

            autopct='%1.1f%%'

        )

        ax2.set_title("Weather Distribution")

        st.pyplot(fig2)

        # Downloadable Report
        report = f'''
WEATHER REPORT

City: {city}

Temperature: {temp} °C

Weather: {weather}

Wind Speed: {wind} km/h

Humidity: {humidity}%

Pressure: {pressure} hPa

Recommended Energy Source: {recommendation}

Reason: {reason}
'''

        st.download_button(

            label="Download Weather Report",

            data=report,

            file_name="weather_report.txt",

            mime="text/plain"

        )