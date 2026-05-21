# Weather-Based Renewable Energy Advisor

## Project Overview

The Weather-Based Renewable Energy Advisor is a Python-based application that analyzes live weather conditions and recommends the most suitable renewable energy source based on environmental data.

The project uses real-time weather API data and provides intelligent renewable energy recommendations such as Solar Energy, Wind Energy, or Hydro Energy depending on weather conditions.

This project was developed as part of an internship milestone to demonstrate Python programming, API integration, data visualization, and dashboard development skills.

---

## Features

- Live Weather Data Fetching
- Renewable Energy Recommendations
- Temperature, Humidity, and Wind Analysis
- Bar Chart Visualization
- Pie Chart Visualization
- Weather Report Generation
- Streamlit Interactive Dashboard
- City-Based Weather Search

---

## Technologies Used

- Python
- Streamlit
- OpenWeatherMap API
- Requests
- Matplotlib
- Pandas

---

## Project Workflow

1. User enters city name
2. System fetches real-time weather data
3. Weather conditions are analyzed
4. Renewable energy recommendation is generated
5. Weather parameters are visualized using charts
6. Weather report is displayed and saved

---

## Renewable Energy Recommendation Logic

- Solar Energy → Clear weather and high temperature
- Wind Energy → High wind speed
- Hydro Energy → Moderate environmental conditions

---

## Installation

Install required libraries using:

```bash
pip install streamlit requests matplotlib pandas
