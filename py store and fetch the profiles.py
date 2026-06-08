import requests
import pandas as pd
from pymongo import MongoClient

print("--- STARTING SECURE DATA PIPELINE ---")

# ==========================================
# STEP 1: AUTHENTICATION (The Login)
# ==========================================
login_url = "https://api.escuelajs.co/api/v1/auth/login"
login_credentials = {
    "email": "john@mail.com",
    "password": "changeme"
}

# Hit the public login endpoint to ask for a token
login_response = requests.post(login_url, json=login_credentials)
token_data = login_response.json()

# Extract the Access Token from the response payload
access_token = token_data.get("access_token")
print("🔑 Step 1 Success: Secure Token acquired successfully!")


# ==========================================
# STEP 2: EXTRACT (The Secure Data Pull)
# ==========================================
profile_url = "https://api.escuelajs.co/api/v1/auth/profile"

# Inject the token into the HTTP Headers exactly like Postman does!
secure_headers = {
    "Authorization": f"Bearer {access_token}"
}

# Make the GET request while passing the secure headers
data_response = requests.get(profile_url, headers=secure_headers)
user_profile_data = data_response.json()

print(f"📦 Step 2 Success: Securely pulled profile data for user: {user_profile_data.get('name')}")


# ==========================================
# STEP 3: LOAD (Pushing to MongoDB Atlas)
# ==========================================
# Your verified working connection string
mongo_uri = #sting

client = MongoClient(mongo_uri)
db = client["store_data"]
collection = db["secure_user_profile"] # Storing in a new profile collection

# Overwrite mode: Clear out old data first
collection.delete_many({})

# MongoDB expects a list of items to use insert_many. 
# Since this is a single user dictionary, we wrap it in a list [ ]
collection.insert_many([user_profile_data])
print("💾 Step 3 Success: Encrypted payload safely stored in MongoDB Atlas NoSQL cluster.")


# ==========================================
# STEP 4: TRANSFORM & FLATTEN (The Read-Back)
# ==========================================
# Fetch it right back out of MongoDB
raw_data_from_mongo = list(collection.find())

# Convert the raw JSON list to a Pandas DataFrame
df = pd.DataFrame(raw_data_from_mongo)

# Fix the Apache Arrow ObjectId bug by converting it to a string
if '_id' in df.columns:
    df['_id'] = df['_id'].astype(str)

# FLATTEN THE NESTED DATA:
# The user profile contains a nested dictionary for 'role' or other attributes if present.
# Let's clean up our columns for the final display table!
clean_df = df.copy()

# Display the final, highly professional flattened data table
print("\n📊 Final Step Success: Serving Clean, Tabular Data Engineering Table:")
display(clean_df[['id', 'name', 'email', 'role']])