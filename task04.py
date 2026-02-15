
import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

products = []

items = soup.select("article.product_pod")

for item in items:
    name = item.select_one("h3 a")["title"]
    price = item.select_one(".price_color").text
    rating = item.select_one("p.star-rating")["class"][1]

    products.append([name, price, rating])

# create dataframe with columns
df = pd.DataFrame(products, columns=["Name", "Price", "Rating"])

# save properly
df.to_csv("products.csv", index=False)

print(df)   # 👈 check before saving
print("Saved successfully")
