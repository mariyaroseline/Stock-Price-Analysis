# Stock Price Analysis Dashboard

## Project Overview

This project focuses on analyzing stock price data using **data analysis, feature engineering, and machine learning techniques**.
The results are visualized through an interactive **Power BI dashboard** and a **Streamlit web app**.

---

## Dataset

* Stock price data (Date, Close Price)
* Cleaned and processed for analysis

---

## Project Workflow

1. Data Collection
2. Data Cleaning & Preprocessing
3. Data Storage (MySQL)
4. Exploratory Data Analysis (EDA)
5. Feature Engineering (Lag values)
6. Statistical Analysis (Moving Averages)
7. Model Building (Linear Regression)
8. Prediction
9. Visualization
10. Insights Generation

---

## Power BI Dashboard

 **Download Dashboard PDF**
 [View Dashboard](outputs/dashboard.pdf)
---

## Key Insights

* The stock is currently in a **short-term downward trend**, indicating recent decline after a peak.
* **Momentum is weak**, suggesting reduced buying pressure in the market.
* The price is near its **lower range**, indicating a possible support level.
* The stock shows **moderate volatility**, providing potential trading opportunities.

---

## Features Implemented

* Moving Averages (7-day & 30-day)
* Trend Analysis
* Lag Features for prediction
* Linear Regression Model
* Interactive Dashboard (Power BI)
* Streamlit App for visualization

---

## Tech Stack

* Python
* Pandas, NumPy, Matplotlib
* MySQL
* Power BI
* Streamlit

---

## Project Structure

```
STOCK_PRICE_ANALYSIS/
│
├── data/
│   └── stock_data.csv
│
├── outputs/
│   ├── trend.png
│   ├── returns.png
│   └── dashboard.pdf
│
├── src/
│   ├── data_loader.py
│   ├── database.py
│   ├── eda.py
│   ├── feature_engineering.py
│   ├── preprocessing.py
│   ├── model.py
│   ├── evaluate.py
│   └── app.py
│
├── main.py
└── README.md
```

---

## Future Improvements

* Add advanced ML models (LSTM, ARIMA)
* Real-time stock data integration
* Deployment on cloud platforms
* Enhanced UI with premium dashboard design

---

## Conclusion

This project demonstrates the complete workflow of stock price analysis, from data preprocessing to visualization and prediction, providing meaningful insights for decision-making.

---

## Author
 Mariya Roseline A
