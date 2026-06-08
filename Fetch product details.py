# Databricks notebook source
#pip install "pymongo[srv]"

# COMMAND ----------

import requests
from pymongo import MongoClient

# 1. EXTRACT: Fetch data from the Platzi API

api_url = "https://api.escuelajs.co/api/v1/products"
response = requests.get(api_url)
products_list = response.json()  # This returns a clean Python list of dictionaries

print(f"Successfully extracted {len(products_list)} products from the API.")

# COMMAND ----------

# 2. LOAD: Push directly to MongoDB Atlas

# connection string
mongo_uri = #sting
# Connect to your Atlas Cloud Cluster
client = MongoClient(mongo_uri)

# Select (or create) a database named 'store_data'
db = client["store_data"]

# Select (or create) a collection named 'api_products'
collection = db["api_products"]

# Clean the table before uploading fresh data (Acts like an 'Overwrite' mode)
collection.delete_many({})

# Drop all the products into MongoDB in one single shot!
if products_list:
    collection.insert_many(products_list)
    print("ETL Success! All records safely inserted into MongoDB Atlas serverless.")
else:
    print("No data found to insert.")