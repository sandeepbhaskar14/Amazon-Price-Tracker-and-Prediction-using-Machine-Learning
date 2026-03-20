# client_app.py
import requests

data = {
    'url': 'https://www.amazon.in/Samsung-Smartphone-Titanium-Whitesilver-Included/dp/B0DSKL9MQ8/ref=sr_1_1_sspa?sr=8-1-spons&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY'
}

# sending data
response = requests.post('http://localhost:5000//add-product', json=data)
print("Server responded with:", response.json())

# receiving data
response = requests.get('http://localhost:5000//list-products')

for product in response.json():
    for key, value in product.items():
        print(key, value)


