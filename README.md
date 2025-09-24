CRUD Project with SQLAlchemy

This repository contains a simple example of CRUD (Create, Read, Update, Delete) using Python, SQLAlchemy, and SQLite.

The goal is to demonstrate how to manage user records in a database in a practical and organized way.

🚀 Technologies Used

Python 3

SQLAlchemy

Pydantic Settings

📂 Project Structure

├── add_new_user.py     # Create and add a new user

├── app_yt.py           # Main script with CRUD examples

├── configs_yt.py       # Database configurations

├── delete_user.py      # Remove a user from the database

├── models_yt.py        # Defines the User model (ORM)

├── query_users.py      # Query registered users

├── update_user.py      # Update data of an existing user

📌 File Descriptions

configs_yt.py → Defines the database URL (sqlite:///base_teste_1.db) and the SQLAlchemy declarative base.

models_yt.py → Contains the User class, which represents the users table in the database.

app_yt.py → Full example script demonstrating how to:

Create users

List users

Fetch users by ID

Update information

Delete records

add_new_user.py → Inserts a new user into the table.

query_users.py → Lists all registered users, ordered by age.

update_user.py → Updates the name of an existing user (example: id=1).

delete_user.py → Deletes a user from the database (example: id=1).

⚙️ How to Run

Clone this repository:

git clone https://github.com/your-username/your-repo.git
cd your-repo


Create and activate a virtual environment:

python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows


Install dependencies:

pip install sqlalchemy pydantic-settings


Run the scripts as needed, for example:

python add_new_user.py
python query_users.py
python update_user.py
python delete_user.py

🗃️ Database

The project uses SQLite by default. The database file will be automatically created as base_teste_1.db in the project root.

To switch to another database, change the DB_URL variable in configs_yt.py.

Example for PostgreSQL:

DB_URL = "postgresql://user:password@localhost:5432/database_name"
