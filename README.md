Smart Financial Portfolio Tracker with Risk Analyzer

A responsive and feature-rich Flask web application for managing personal investments, analyzing risk, and visualizing financial health.

## 🚀 Features

* User Authentication** – Sign up and login securely with username, password, email, and contact number
* Investment Tracking** – Add, view, and delete investments with name, amount, and type
* Risk Visualization** – Analyze diversification with interactive pie charts (Chart.js)
* Total Portfolio Value** – Auto-calculates and displays total investment
* Modern Interface** – Styled login/signup forms and a clean dashboard layout
* Mobile-Friendly** – Responsive design for better accessibility

## 💻 Tech Stack

* **Backend**: Flask (Python)
* **Frontend**: HTML, CSS, Jinja2
* **Database**: SQLite
* **Charts**: Chart.js

##  Screenshots

> Add these to `/static/screenshots/`

* Login Page
* Signup Page
* Dashboard with Pie Chart
* Add/Delete Investments UI

## 🛠️ Installation

```bash
git clone https://github.com/your-username/portfolio-tracker.git
cd portfolio-tracker
pip install -r requirements.txt
python init_db.py
python app.py
```

Then open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## 🌐 Live Demo

> Coming soon or deploy using [Render](https://render.com/), [Replit](https://replit.com/), or [Heroku](https://heroku.com/).

## 📂 Folder Structure

```
portfolio-tracker/
├── app.py
├── init_db.py
├── templates/
│   ├── login.html
│   ├── signup.html
│   └── index.html
├── static/
│   ├── style.css
│   └── screenshots/
├── database.db
└── README.md
```


