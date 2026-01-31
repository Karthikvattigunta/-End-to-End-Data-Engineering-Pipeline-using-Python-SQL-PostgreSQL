import pandas as pd 
from datetime import datetime
from extract import data_from_url

def transform_data(url):
    original_data=data_from_url(url)
    hourly = original_data['hourly']
    df_hourly = pd.DataFrame({
    'time': hourly['time'],
    'temperature': hourly['temperature_2m'],
    'windspeed': hourly['windspeed_10m'],
    'winddirection':hourly['winddirection_2m']
    })
    #print(df_hourly['time'])
    df_hourly["temp_c"]= df_hourly["temperature"]
    df_hourly["time"] = pd.to_datetime(df_hourly["time"])
    df_hourly["date_in_central"] = (
    df_hourly["time"]
        .dt.tz_localize("UTC")
        .dt.tz_convert("US/Central")
        )
    
    df_hourly.drop(columns=["winddirection"],inplace=True)
    df_hourly.drop(columns=["time"],inplace=True)
    df_hourly.drop(columns=["temperature"],inplace=True)
    return df_hourly
    

if __name__== "__main__":
     url = "https://api.open-meteo.com/v1/forecast?latitude=40.71&longitude=-74.01&hourly=temperature_2m,windspeed_10m,winddirection_2m"

     transform_data(url)


