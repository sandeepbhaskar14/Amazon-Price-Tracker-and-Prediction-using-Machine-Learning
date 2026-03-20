import requests
from bs4 import BeautifulSoup

url = 'https://www.amazon.in/Samsung-Smartphone-Titanium-Whitesilver-Included/dp/B0DSKL9MQ8/?_encoding=UTF8&ref_=pd_hp_d_atf_ci_mcx_mr_ca_hp_atf_d'  # Example ASIN for PS5

payload = { 'api_key': '6dc1ad8e8f198acf7576aab76cd65cd3', 'url': url }
r = requests.get('https://api.scraperapi.com/', params=payload)
# print(r.text)



# Use a random user-agent to reduce chances of being blocked
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Accept-Language': 'en-US,en;q=0.9',
    'Accept-Encoding': 'gzip, deflate, br',
    'Connection': 'keep-alive',
    'Referer': 'https://www.amazon.in/',
}

# response = requests.get(url, headers=headers)

file = open('product_specs.html', 'w', encoding='utf-8')
file.write(r.text)
file.close()


if r.status_code == 200:
    soup = BeautifulSoup(r.content, 'html.parser')
    print(soup.title.text)

    # Look for the specifications table
    # specs = soup.find(id="productDetails_techSpec_section_1")
    specs = soup.find(class_="a-keyvalue prodDetTable")
    if not specs:
        specs = soup.find('table', {'id': 'productDetails_detailBullets_sections1'})
                                        
    if specs:
        for row in specs.find_all('tr'):
            key = row.find('th').text.strip()
            value = row.find('td').text.strip()
            print(f"{key}: {value}")
    else:
        print("Specifications table not found.")
else:
    print(f"Failed to retrieve the page. Status code: {r.status_code}")
