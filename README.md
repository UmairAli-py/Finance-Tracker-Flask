# 💰 Finance Tracker Pro

A professional, full-stack Python web application designed to help users track their daily income and expenses. This project features a secure authentication system, real-time balance calculations, and a clean user interface.

## 🚀 Features
*   **User Authentication:** Secure Sign-up and Login functionality using password hashing (Werkzeug).
*   **Personal Dashboard:** Users can only view and manage their own financial data.
*   **Transaction Management:** Full CRUD (Create, Read, Update, Delete) operations for income and expense records.
*   **Live Calculations:** Automatically calculates Total Income, Total Expenses, and Current Balance.
*   **Responsive Design:** A clean and user-friendly interface built with custom CSS.

## 🛠️ Tech Stack
*   **Backend:** Flask (Python)
*   **Database:** SQLite with SQLAlchemy ORM
*   **Authentication:** Flask-Login
*   **Frontend:** HTML5, CSS3, Jinja2 Templating

## 📋 Installation & Setup

Follow these steps to run the project on your local machine:

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/UmairAli-py/Finance-Tracker-Flask.git](https://github.com/UmairAli-py/Finance-Tracker-Flask.git)
    cd Finance-Tracker-Flask
    ```

2.  **Create and activate a Virtual Environment:**
    ```bash
    python -m venv venv
    # For Windows:
    venv\Scripts\activate
    # For Mac/Linux:
    source venv/bin/activate
    ```

3.  **Install the required libraries:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the application:**
    ```bash
    python app.py
    ```

5.  **Access the app:**
    Open your browser and go to `http://127.0.0.1:5000`

## 📂 Project Structure
*   `app.py`: Main application logic and routes.
*   `models.py`: Database schema for User and Transaction models.
*   `templates/`: HTML files for Dashboard, Login, Signup, and Editing.
*   `static/`: CSS files for styling.
*   `requirements.txt`: List of dependencies.
*   `.gitignore`: Prevents sensitive data (like `.db` files) from being uploaded.

## 📄 License
This project was developed as a learning exercise in Python web development. Feel free to explore, fork, and modify it!

---
Developed with ❤️ by [Umair Ali](https://github.com/UmairAli-py)