import streamlit as st
import requests
from dotenv import load_dotenv
import os

st.set_page_config(page_title="The Weather App",page_icon="🌥️",layout="centered")
st.title("Weather App 🌥️")

st.write("Enter the City name and click the button to get the weather information for that city.")
city = st.text_input("Enter The City Name").strip()

API_URL = os.getenv('WEATHER_API_URL')

if(st.button("Get Weather Information")==True):
    response= requests.get(API_URL)
    if(response.status_code==200):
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

    else:
        st.error("City Not Found. Please Enter a Valid City Name.")