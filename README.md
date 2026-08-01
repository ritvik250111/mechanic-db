# 🛠️ Mechanic Shop API

Welcome to the **Mechanic Shop API**! This is a backend REST API built with Flask designed to manage the day-to-day operations of an auto repair shop. It handles everything from customer accounts and vehicle tracking to inventory management and service tickets.

Whether you are booking a car for service or managing a team of mechanics, this API provides the foundational data structure and security to keep the shop running smoothly.

## ✨ Features

* **👥 Role-Based Access Control:** Distinct user flows for Customers and Mechanics using JWT authentication.
* **🚗 Fleet & Service Management:** Customers can manage their cars, while Mechanics can generate and update service tickets.
* **📦 Inventory Tracking:** Keep tabs on parts, prices, and stock levels.
* **🛡️ Security & Performance:** Built-in rate limiting (to prevent spam) and route caching (for faster data retrieval).
* **🧪 Fully Tested:** Comprehensive unit test suite to ensure everything works as expected.

## 💻 Tech Stack

* **Framework:** Python / Flask
* **Database:** SQLite (default for development) / SQLAlchemy (ORM)
* **Serialization:** Marshmallow
* **Authentication:** JSON Web Tokens (JWT)

---

## 🚀 Getting Started

Follow these steps to get the API running on your local machine.

### 1. Clone & Set Up the Environment
First, get the code and set up a virtual environment to keep your dependencies isolated.

```bash
# Create the virtual environment
python -m venv venv

# Activate it (Mac/Linux)
source venv/bin/activate
# Or on Windows: venv\Scripts\activate
