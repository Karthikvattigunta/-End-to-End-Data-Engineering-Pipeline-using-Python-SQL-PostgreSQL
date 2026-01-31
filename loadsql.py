import psycopg2
from transform import transform_data

def load_data(url, city_name):
    conn = psycopg2.connect(
        dbname="Weatherdata",
        user="postgres",
        password="Skubyluu@123",
        host="localhost",
        port="5432"
    )


    try:
        cur = conn.cursor()
        print("✅ Connected to database")
        sql = f"""
            CREATE TABLE IF NOT EXISTS Weather_data_{city_name.lower()} (
                s_no SERIAL PRIMARY KEY,
                wind_speed REAL NOT NULL,
                temp_c REAL NOT NULL,
                date_in_central TIMESTAMPTZ
            )
            """
        cur.execute(sql)
        conn.commit()

        data=transform_data(url)
        sql = f"""
            INSERT INTO Weather_data_{city_name.lower()}
            (wind_speed, temp_c, date_in_central)
            VALUES (%s, %s, %s)
            """

        records = [
            (round(row.windspeed,2), round(row.temp_c,2), row.date_in_central)
            for row in data.itertuples(index=False)
        ]

        cur.executemany(sql, records)
        conn.commit()
        conn.close()

    except Exception as e:
        conn.rollback()
        print("❌ Error:", e)

    finally:
        cur.close()
        conn.close()
        print("🔒 Connection closed")


if __name__== "__main__":
    url = "https://api.open-meteo.com/v1/forecast?latitude=40.71&longitude=-74.01&hourly=temperature_2m,windspeed_10m,winddirection_2m"
    url_2= "https://api.open-meteo.com/v1/forecast?latitude=33.2148&longitude=-97.1331&hourly=temperature_2m,windspeed_10m,winddirection_2m"
    url_3="https://api.open-meteo.com/v1/forecast?latitude=16.6805&longitude=80.7830&hourly=temperature_2m,windspeed_10m,winddirection_2m" #agiripalli
    city_name = "new_york"
    load_data(url_2,"denton")


