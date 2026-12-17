import streamlit as st
import requests
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(page_title="The Weather App",page_icon="🌥️",layout="centered")
st.title("Weather App 🌥️")

st.write("Enter the City name and click the button to get the weather information for that city.")
city = st.text_input("Enter The City Name").strip()

API_URL = "https://api.openweathermap.org/data/2.5/weather"
API_KEY = os.getenv("WEATHER_API_KEY")
if not API_KEY:
    try:
        API_KEY = st.secrets.get("WEATHER_API_KEY")
    except FileNotFoundError:
        API_KEY = None

if st.button("Get Weather Information"):
    if not city:
        st.error("Please enter a city name.")
    elif not API_KEY:
        st.error("Set WEATHER_API_KEY in your environment or Streamlit secrets.")
    else:
        try:
            response = requests.get(
                API_URL,
                params={"q": city, "appid": API_KEY, "units": "metric"},
                timeout=10,
            )
        except requests.RequestException:
            st.error("Could not reach the weather service. Please try again.")
        else:
            if response.status_code == 200:
                data = response.json()
                st.success("Weather Information Fetched Successfully!")

                # Fetch the weather information in variable
                temperature = data['main']['temp']
                humidity = data['main']['humidity']
                wind_speed = data['wind']['speed']
                weather = data['weather'][0]['main']
                name = data['name']
                country = data['sys']['country']

                st.subheader(f"Weather for {name}, {country}")

                col1,col2 = st.columns(2)
                #col3,col4,col5= st.columns(3)   # its also working 2 col in first row and 3 col in second row but i want all in one row so i used below code.
                col3,col4  = st.columns(2)
                col1.metric('Temperature',f'🌡️{temperature} ℃')
                col2.metric('Humidity',f'💧{humidity} %')
                col3.metric('Wind Speed',f'🍃{wind_speed} m/s')
                col4.metric('Weather',f'🌥️{weather}')
                # col5.metric('City',f'🏙️{name}')  # Its Working Fine.
                # st.metric('Country',f'{country}')

            elif response.status_code == 404:
                st.error("City not found. Please enter a valid city name.")
            else:
                st.error(f"Weather service returned an error (HTTP {response.status_code}).")