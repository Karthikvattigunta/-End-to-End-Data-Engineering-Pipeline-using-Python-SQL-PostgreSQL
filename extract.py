import requests
import logging



def data_from_url(url):
        try:
            response = requests.get(url)
            response.raise_for_status()
            logging.info("Data extracted successfully")
            return response.json()

        except Exception as e:
            logging.error(f"Extraction failed: {e}")
            raise

if __name__ == "__main__":
    url = "https://api.open-meteo.com/v1/forecast?latitude=40.71&longitude=-74.01&current_weather=true"
    url_2 = "https://api.open-meteo.com/v1/forecast?latitude=40.71&longitude=-74.01&hourly=temperature_2m,windspeed_10m"
    data=data_from_url(url)
    print(data)    