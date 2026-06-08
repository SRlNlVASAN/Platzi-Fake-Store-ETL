# Databricks notebook source
#pip install "pymongo[srv]"

# COMMAND ----------

import pandas as pd
from pymongo import MongoClient

# 1. Connect to your MongoDB Atlas using your working connection string
mongo_uri = #sting
client = MongoClient(mongo_uri)
db = client["store_data"]
collection = db["api_products"]

# 2. Fetch all documents from the collection
# collection.find() grabs everything
all_products = list(collection.find())

# 3. Convert the list of JSON documents into a Pandas DataFrame (Table format)
df = pd.DataFrame(all_products)

if '_id' in df.columns:
    df['_id'] = df['_id'].astype(str)

# 4. View it as a beautiful, interactively queryable table inside Databricks
display(df)

# COMMAND ----------

# 1. Keep a copy of our original data so we don't mess it up
clean_df = df.copy()

# 2. Extract the category name from inside the category dictionary
# This reaches into the dictionary and pulls out the value for the 'name' key
clean_df['category_name'] = clean_df['category'].str['name']

# 3. Extract the primary image from the images list
# This grabs the first element (index 0) out of the list of image URLs
clean_df['primary_image'] = clean_df['images'].str[0]

# 4. Now, drop the original messy, nested columns so our table stays clean
clean_df = clean_df.drop(columns=['category', 'images'], errors='ignore')

# 5. Rearrange columns so it looks professional (Optional)
# Let's just look at our newly polished table!
display(clean_df[['id', 'title', 'price', 'category_name', 'primary_image']])