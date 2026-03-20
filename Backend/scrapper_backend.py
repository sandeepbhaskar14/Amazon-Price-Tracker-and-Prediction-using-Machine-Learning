import requests
from bs4 import BeautifulSoup

def scrape_amazon_product(url):
    payload = { 'api_key': '6dc1ad8e8f198acf7576aab76cd65cd3', 'url': url }
    # r = requests.get('https://api.scraperapi.com/', params=payload)

    # file = open('product_specs.html', 'w', encoding='utf-8') 
    # file.write(r.text)
    # file.close()

    status_code = 200

    file = open('product_specs.html', 'r', encoding='utf-8')
    data = file.read()
    file.close()

    specifications = {}
    if status_code == 200:
        soup = BeautifulSoup(data, 'html.parser')
        print(soup.title.text)
        
        # Find image tag (adjust selector based on site structure)
        # Try to find the image by ID
        image_tag = soup.find('img', {'id': 'landingImage'})
        
        if image_tag:
            image_url = image_tag.get('data-old-hires') or image_tag.get('src')
            print(image_url)
        else:
            print("Image tag not found.")
            
        # Download and save image
        # img_data = requests.get(image_url).content
        # with open('static/product_image.jpg', 'wb') as handler:
        #     handler.write(img_data)
        
        title = soup.title.text
        price = soup.find(class_ = "a-price-whole").text
        
        if not title:
            title = 'No Title Found'
        if not price:
            price = None

        # Look for the specifications table
        # specs = soup.find(id="productDetails_techSpec_section_1")
        specs = soup.find(class_="a-keyvalue prodDetTable")
        if not specs:
            specs = soup.find('table', {'id': 'productDetails_detailBullets_sections1'})
                                            
        if specs:
            for row in specs.find_all('tr'):
                key = row.find('th').text.strip()
                value = row.find('td').text.strip()
                specifications[key] = value
                # print(f"{key}: {value}")
        else:
            specs = 'No specs available'
            specifications['info'] = specs
            print("Specifications table not found.")
    else:
        print("Failed to retrieve the page. Status code: 503")
        return 503
        # print(f"Failed to retrieve the page. Status code: {r.status_code}")
    
    return [specifications, title, price]
