import requests
from bs4 import BeautifulSoup

status_code = 200

file = open('product_specs.html', 'r', encoding='utf-8')
data = file.read()
file.close()

if status_code == 200:
    soup = BeautifulSoup(data, 'html.parser')
    
    # Find image tag (adjust selector based on site structure)
    # Try to find the image by ID
    image_tag = soup.find('img', {'id': 'landingImage'})
    
    if image_tag:
        image_url = image_tag.get('data-old-hires') or image_tag.get('src')
        print(image_url)
    else:
        print("Image tag not found.")
        print(None)
    
    # Download and save image
    img_data = requests.get(image_url).content
    with open('product_image.jpg', 'wb') as handler:
        handler.write(img_data)