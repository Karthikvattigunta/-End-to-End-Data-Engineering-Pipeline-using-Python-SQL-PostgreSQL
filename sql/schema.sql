import psycopg2

conn = psycopg2.connect(
    dbname="weatherdata",
    user="postgres",
    password="Skubyluu@123",
    host="localhost",
    port="5432"
)



create table if not exists Weather_data_newyork (
    s_no serial primary key,
    wind_speed real not null,
    temp_c real not null,
    data_in_central timestamptz

)

