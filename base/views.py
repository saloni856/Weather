from django.shortcuts import render
import requests
# Create your views here.
api_key='c69d6edc39838ef2bd4a595829e66e9d'
def home(request):
    api='https://api.openweathermap.org/data/2.5/weather?q={city name}&appid={API key}'
    # city_name='Delhi'
    # resp=requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}')
    # print(resp)
    # print(resp.json())
    if 'city' in request.GET:
        city=request.GET['city']
        print(city)
        # resp=requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}')
        resp = requests.get( f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
)
        py_data=resp.json()
        print(py_data)
        return render(request,'home.html',{'data':py_data})
    
    return render(request,'home.html')

#we need to send the request through the api
#endpoint-weather
#cityname name,apikey

# pip install requests
#to send the http request we need this requests library