# 🏦 Loan Approval Prediction App

[![Open in Spaces](https://huggingface.co/datasets/huggingface/badges/resolve/main/open-in-hf-spaces-sm-dark.svg)](https://huggingface.co/spaces/Risha1811/Ecommerce-FastAPI-Prod)

![Loan Approval Banner](img/image.png)

> A Machine Learning-powered web application that predicts optimal loan approval decisions based on applicant financial data.

## 📋 Overview

This project is a Flask-based web application designed to streamline the loan approval process. By leveraging a pre-trained Machine Learning model (`ridge_model`), it analyzes key financial indicators—such as income, credit score, and property value—to predict whether a loan should be approved or denied.

The system provides a clean, user-friendly interface for bank officials or users to input applicant details and receive instant predictions.

## ✨ Features

- **🚀 Instant Predictions:** Real-time loan approval status using a Ridge Regression model.
- **📊 Data-Driven:** Considers 8+ critical financial factors including Income, CIBIL Score, and Assets.
- **🌐 Web Interface:** Simple and intuitive form for data entry.
- **⚙️ Robust Backend:** Built with Flask for reliable performance.

## 🛠️ Tech Stack

### Backend & ML
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)

### Frontend
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)

## 📸 Screenshots

| Prediction Interface | Approval Result |
|:--------------------:|:---------------:|
| ![Interface](img/image.png) | ![Result](img/image2.png) |

*(See more usage examples in the `img/` folder)*

## 🚀 How to Run Locally

Follow these steps to set up the project on your local machine.

### Prerequisites
- Python 3.7+ installed

### Installation

1.  **Clone the repository** (or download the source code):
    ```bash
    git clone https://github.com/RISHA1811/Loan-Approved-Model.git
    cd Loan-Approved-Model
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the application**:
    ```bash
    python application.py
    ```

4.  **Access the App**:
    Open your browser and navigate to: `http://localhost:8000`

## 📂 Project Structure

```
Loan-Approval/
├── application.py       # Main Flask application file
├── requirements.txt     # Python dependencies
├── model/               # Serialized ML models
│   ├── ridge.pkl        # Ridge Regression model
│   └── scaler.pkl       # Standard Scaler
├── templates/           # HTML templates
│   ├── index.html       # Input form
│   └── approved.html    # Result page
├── img/                 # Project images and screenshots
└── README.md            # Project documentation
```

---
<p align="center">
  Made with ❤️ by Risha using Python & Flask
</p>
