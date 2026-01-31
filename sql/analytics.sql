
""" select weather data from new york city"""
select * from Weather_data_newyork

""" select weather data from agiripalli city"""
select * from Weather_data_agiripalli

""" select weather data from denton city"""
select * from Weather_data_Denton


""" select weather data from new york city of heighest 5 cloumns"""
select * from Weather_data_newyork
order by temp_c desc
limit 5;

""" selecting average  weather data from new york city"""

select avg (temp_c)  from Weather_data_newyork;


""" selecting  the wind_speed and temperature """
SELECT
    wind_speed,
    ROUND(AVG(temp_c)::numeric, 2) AS avg_temp_c
FROM Weather_data_newyork
GROUP BY wind_speed
ORDER BY wind_speed;


""" Aligning the temperature and windspeed of two tables side by side """

SELECT
    ny.date_in_central,
    ny.temp_c AS newyork_temp,
    ag.temp_c AS agiripalli_temp,
	ny.wind_speed AS windspeed_ny,
	ag.wind_speed AS windspeed_ag
FROM weather_data_newyork ny
JOIN weather_data_agiripalli ag
    ON ny.date_in_central = ag.date_in_central
ORDER BY ny.date_in_central;