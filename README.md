# Commodity Price Forecasting Project

## 📖 Project Overview
This project uses Machine Learning to predict the future daily prices of 23 major global commodities, including **Gold, Oil, Natural Gas, Corn, and Coffee**.

The goal was to build a robust Time-Series forecasting system that can predict tomorrow's closing price based on historical market data.

## 🎯 Objective
Financial markets are volatile and difficult to predict. The objective of this project is to:
1.  **Analyze historical data** to find patterns in price movements.
2.  **Engineer features** that capture market trends (e.g., is the price rising over the last week?) and volatility (e.g., how unstable is the price?).
3.  **Train a Machine Learning model** (Random Forest) to predict 23 different prices simultaneously.
4.  **Beat the "Naive" Baseline**: Prove that the AI model is better than simply guessing "tomorrow's price will be the same as today's."

## 🧠 How It Works
The project follows a standard Data Science pipeline:

1.  **Data Cleaning**: We process raw daily data, handling missing values and ensuring chronological order.
2.  **Feature Engineering**:
    *   **Lag Features**: We look at prices from 1 to 5 days ago.
    *   **Rolling Features**: We calculate the 7-day average trend and volatility to give the model context.
3.  **Model Training**: We use a **Multi-Output Random Forest Regressor**. This allows us to train a single model that understands the relationships between different commodities.
4.  **Evaluation**: We test the model on the most recent 20% of the data (data the model has never seen) to simulate real-world performance.

## 💾 SQL Analysis
In addition to Python-based modeling, this project includes a SQL component for data inspection and analysis.
*   **Queries**: `sql_analysis/analysis.sql` contains queries to calculate yearly averages, find periods of high volatility, and inspect raw records.
*   **Execution**: A dedicated script loads the data into an in-memory database to execute these queries for verification.

## 📊 Key Results
The model predicts the next-day price for all 23 commodities.
*   It generates forecast plots comparing **Predicted vs. Actual** prices.
*   It calculates **RMSE (Root Mean Squared Error)** to measure accuracy.
*   It compares performance against a baseline to ensure the model is adding real value.

## 🛠️ Tech Stack
*   **Python**: Core programming language.
*   **Pandas**: For data manipulation and time-series handling.
*   **Scikit-Learn**: For the Random Forest model and evaluation metrics.
*   **Matplotlib/Seaborn**: For visualizing the forecasts.

---

### ⚡ Quick Start
To run the full analysis and generate the forecast plots, simply run the scripts/run_pipeline.ipynb file.
