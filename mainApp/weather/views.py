from django.shortcuts import render
import json
import urllib.request
from datetime import datetime

def get_wind_direction(deg):
    directions = ['North', 'NorthEast', 'East', 'SouthEast',
                  'South', 'SouthWest', 'West', 'NorthWest']
    ix = int((deg + 22.5) / 45) % 8
    return directions[ix]

def index(request):
    if request.method == 'POST':
        city = request.POST.get('city')

        # Main weather API
        url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=08a2c33bf8044c9d967217b8f50aea7f&units=metric'
        res = urllib.request.urlopen(url).read()
        json_data = json.loads(res)

        # Extract coordinates for UV API
        lat = json_data['coord']['lat']
        lon = json_data['coord']['lon']

        # UV Index API (One Call API)
        #paid for
        
        # uv_url = f'https://api.openweathermap.org/data/2.5/onecall?lat={lat}&lon={lon}&appid=08a2c33bf8044c9d967217b8f50aea7f'
        # uv_res = urllib.request.urlopen(uv_url).read()
        # uv_data = json.loads(uv_res)

        # Convert sunset time
        sunset_timestamp = json_data['sys']['sunset']
        sunset_time = datetime.fromtimestamp(sunset_timestamp).strftime('%H:%M:%S')

        # Wind direction
        wind_deg = json_data['wind']['deg']
        wind_direction = get_wind_direction(wind_deg)
        
        
        # UV approximation using cloud cover (free trick)
        clouds = json_data['clouds']['all']
        if clouds < 20:
            uv = "High"
        elif clouds < 50:
            uv = "Moderate"
        else:
            uv = "Low"

        data = {
            "country_code": json_data['sys']['country'],
            "coordinates": f"{lon}, {lat}",
            "temp": f"{json_data['main']['temp']} °C",
            "pressure": json_data['main']['pressure'],
            "humidity": json_data['main']['humidity'],
            "weather_status": json_data['weather'][0]['description'],
            "sunset": sunset_time,
            "uv": uv,
            "northwest": wind_direction,
        }

    else:
        city = ''
        data = {}

    return render(request, 'index.html', {'city': city, 'data': data})
