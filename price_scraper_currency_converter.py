import requests
import pandas as pd
from bs4 import BeautifulSoup
import pandas as pd
import json

api_key = "3620a4552d1b12b817901f95"

api_url = "https://v6.exchangerate-api.com/v6/3620a4552d1b12b817901f95/pair/KES/USD"
rate = requests.get(api_url)
# print(rate.status_code)
data = rate.json()
conversion_rate = data["conversion_rate"]
# print(conversion_rate)

headers = {
    "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko)"
}

url = "https://www.jumia.co.ke/"
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.content, "html.parser")
products = soup.select("article.prd")
product_list=[]
for product in products[:10]:
    title = product.select_one(".name").text
    price = product.select_one(".prc").text
    cleaned_currency = price.replace("KSh", "").replace(",", "").strip()
    
    if cleaned_currency:
        initial_price = float(cleaned_currency)
        converted_price = round(conversion_rate * initial_price, 2)
        final_conversion = { "name": title,
                            "price in kes":initial_price,
                            "converted price": converted_price
                            }
        product_list.append(final_conversion)
        # print(product_list)
with open("product_list.json", "w" ) as f:
    json.dump(product_list, f)
df = pd.DataFrame(product_list)
df.to_excel("product_list.xlsx")
print(df)   
        
        

   
