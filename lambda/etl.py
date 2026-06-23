import requests
import pandas as pd
import json
from datetime import datetime

url = "https://fakestoreapi.com/products"

print("Starting ETL Pipeline")

data = requests.get(url).json()

with open("../sample_data/products.json", "w") as f:
    json.dump(data, f, indent=4)

df = pd.DataFrame(data)

df = df[['id', 'title', 'price', 'category']]

df['price'] = df['price'].astype(float)

df['created_at'] = datetime.now()

df.to_csv(
    "../sample_data/transformed_products.csv",
    index=False
)

print("Pipeline Complete")