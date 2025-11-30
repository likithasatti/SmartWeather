from django.shortcuts import render
from django.contrib import messages
import requests
import datetime

UNSPLASH_ACCESS_KEY = 'SQaNV2TLh-aCZvGHR1rPvT5QQO--p1ca9JDCoPQrZX0'

# NEW: Home page with welcome message
def homepage(request):
    return render(request, 'weatherapp/home.html')

# Existing weather functionality moved to a new view name
def weather_view(request):
    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'Indore'

    weather_url = f'http://api.openweathermap.org/data/2.5/weather?q={city}&appid=81abfeeb59f87cfe837d55052bd6bb18'
    PARAMS = {'units': 'metric'}
    image_url = '/static/default.jpg'

    # 🔍 Fetch background image from Unsplash
    try:
        unsplash_url = f"https://api.unsplash.com/search/photos?query={city}+city&client_id={UNSPLASH_ACCESS_KEY}&orientation=landscape&per_page=1"
        response = requests.get(unsplash_url).json()
        results = response.get('results')

        if results and len(results) > 0:
            image_url = results[0]['urls']['full']
    except Exception as e:
        print(f"Image fetch failed: {e}")

    # 🌤 Fetch weather
    try:
        data = requests.get(weather_url, PARAMS).json()
        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']
        day = datetime.date.today()

        return render(request, 'weatherapp/index.html', {
            'description': description,
            'icon': icon,
            'temp': temp,
            'day': day,
            'city': city,
            'exception_occurred': False,
            'image_url': image_url
        })

    except KeyError:
        messages.error(request, 'City information is not available to the Weather API.')
        day = datetime.date.today()
        return render(request, 'weatherapp/index.html', {
            'description': 'clear sky',
            'icon': '01d',
            'temp': '25',
            'day': day,
            'city': 'Indore',
            'exception_occurred': True,
            'image_url': image_url
        })
