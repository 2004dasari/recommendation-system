# 🚀 Product Recommendation System

## 📌 Overview

This project is a backend-based recommendation system built using **FastAPI**. It provides **personalized product recommendations** based on user interactions such as views, clicks, and purchases.

The system uses a **weighted scoring mechanism** and an efficient **heap (priority queue)** approach to return the top recommended products.

---

## 🎯 Features

* RESTful APIs built with FastAPI
* Add users, products, and user activities
* Bulk data insertion using a single API
* Personalized recommendations based on user behavior
* Efficient top-K selection using **heap (priority queue)**

---

## 🧠 Recommendation Logic

Each user action is assigned a weight:

* View → 1
* Click → 2
* Purchase → 3

### Workflow:

1. Track user interactions
2. Calculate scores for each product
3. Use heap to retrieve top 5 products
4. Return recommendations in ranked order

---

## ⚙️ Tech Stack

* **Language:** Python
* **Framework:** FastAPI
* **Database:** SQLite
* **ORM:** SQLAlchemy

---

## 📂 Project Structure

```
recommendation-system/
│── main.py
│── models.py
│── schemas.py
│── database.py
│── recommender.py
```

---

## ▶️ Running the Project

### Install dependencies

```
pip install -r requirements.txt
```

### Start server

```
uvicorn main:app --reload
```

### API Documentation

Open in browser:

```
http://127.0.0.1:8000/docs
```

---

## 📡 API Endpoints

* POST /add_user
* POST /add_product
* POST /activity
* POST /bulk_add
* GET /recommend/{user_id}

---

## 🧪 Example

### Input

```json
{
  "products": [
    { "name": "Phone", "category": "Electronics" }
  ],
  "activities": [
    { "user_id": 1, "product_id": 1, "action": "purchase" }
  ]
}
```

### Output

```json
[
  { "id": 1, "name": "phone" }
]
```

---

## 🚀 Performance

* Uses **heap (priority queue)** instead of full sorting
* Improves efficiency from **O(n log n) to O(n log k)**
* Suitable for scalable recommendation systems

---

## 👩‍💻 Author

**Nandini Dasari**
