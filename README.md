# 🚀 Secure Token-Based Ingestion Pipeline

This project implements a secure, token-based ETL pipeline utilizing the **Platzi Fake Store API** as its primary data source. The pipeline automates session authentication, secure data extraction, NoSQL cloud storage, and relational transformation using **Databricks Serverless** and **MongoDB Atlas**.

---

## 🔌 API & Integration Details

### 🔐 Authentication Flow
The pipeline interfaces with a secure JWT (JSON Web Token) authentication layer to access protected endpoints. 

1. **Token Generation:** A `POST` request containing encrypted service credentials is submitted to the login gateway.
2. **Bearer Injection:** The API issues an ephemeral `access_token`, which the pipeline dynamically captures and injects into the HTTP headers (`Authorization: Bearer <token>`) for subsequent extraction routines.


```

[Client App] --( POST /auth/login )--> [Auth Server]
[Client App] <--( Returns JWT Token )-- [Auth Server]
[Client App] --( GET /profile + Bearer Token )--> [Secure Resource API]

```

### 🛰️ API Endpoints Used

| Endpoint | HTTP Method | Auth Required | Data Payload Description |
| :--- | :--- | :--- | :--- |
| `/api/v1/auth/login` | `POST` | No | System access credentials (Email/Password) |
| `/api/v1/auth/profile` | `GET` | **Yes (JWT)** | Authenticated user profile matrix (`id`, `name`, `role`, etc.) |
| `/api/v1/products` | `GET` | No | E-commerce catalog items containing nested JSON matrices |

---

## 🏗️ Data Architecture & Pipeline Flow

The ingestion pipeline transitions through data maturity zones modeled loosely after the **Medallion Architecture**, handling data type anomalies and un-nesting structures along the way.


```

[ Live API Endpoints ]
│
▼  (Extract & Load)
┌────────────────────────────────┐
│  MongoDB Atlas Cloud (NoSQL)   │  ◄── [Bronze Layer: Raw semi-structured JSON]
└────────────────────────────────┘
│
▼  (Transform / Fetch)
┌────────────────────────────────┐
│      Databricks Engine         │  ◄── Apache Arrow Data-Type Cast (`_id` to String)
└────────────────────────────────┘
│
▼  (Flatten / Vectorize)
┌────────────────────────────────┐
│    Polished Pandas DataFrame   │  ◄── [Silver Layer: Flat Relational Table Layout]
└────────────────────────────────┘

```

### 🗃️ Semi-Structured JSON vs. Relational Transformation

Because APIs natively handle data in semi-structured JSON formats, the pipeline performs structural vectorization to flatten nested arrays and objects into clear rows and columns for downstream analytical consumption.

#### 1. JSON Document Representation (MongoDB Collection Storage)
Data is loaded into the cloud layer retaining its hierarchical format, tracking internal object references:
```json
{
  "_id": {"$oid": "6664539ca73fd6012c8b8a01"},
  "id": 1,
  "name": "John Doe",
  "email": "john@mail.com",
  "role": "customer",
  "category": {
    "id": 3,
    "name": "Electronics"
  }
}

```

#### 2. Vectorized Transformation Target (Databricks Presentation)

Using optimized vectorized string manipulation, nested dictionaries and lists are cracked open. Highly specific tracking fields (like MongoDB's internal `ObjectId`) are securely cast into standard standard string types to prevent Apache Arrow serialization boundaries from crashing downstream compute processes:

| id | name | email | role | category_name |
| --- | --- | --- | --- | --- |
| 1 | John Doe | john@mail.com | customer | Electronics |

---

## 🔒 Security & Credential Isolation

To comply with enterprise cloud data engineering practices and prevent data breaches, **no cloud infrastructure credentials or database connection URIs are hardcoded within the source files.** The repository utilizes session-isolated notebook parameters and runtime file-masking configuration layers:

* External targets utilize runtime system memory injection (`os.environ`).
* Production credentials are bound to standard `.gitignore` blocklists to prevent unintended exposures during remote tracking pushes (`git push`).

```

```


give this as a markdown file with good formaiting, and explain this mini project