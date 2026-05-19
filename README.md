# 📈 Data-Driven Stock Analysis & Forecasting

An end-to-end time series forecasting pipeline predicting NSE stock prices using ARIMA, Prophet, and LSTM models. It features automated portfolio allocation, volatility analysis (GARCH/STL), and an interactive Plotly Dash visualization dashboard. Developed as part of the IIT Guwahati Consulting & Analytics Club Capstone Project.

![Model Radar](plots/task6_radar.png)

## 🚀 Features

- **Automated Data Processing**: Fetches and cleans historical daily stock data directly from Yahoo Finance (`yfinance`).
- **Time Series Forecasting**: Utilizes statistical models (ARIMA), additive models (Facebook Prophet), and Deep Learning (LSTM networks) to forecast stock prices 5 days into the future.
- **Ensemble Strategy**: Combines predictions from all three models to minimize bias and improve directional accuracy.
- **Volatility & Trend Analysis**: Uses GARCH(1,1) for conditional volatility modeling and STL Decomposition for trend strength analysis.
- **Dynamic Portfolio Construction**: Automatically allocates a ₹10,00,000 capital pool across 5 sectors using a blend of Forecast-Guided (A) and Volatility-Aware (B) weighting strategies.
- **Interactive Dashboard**: A beautiful Plotly Dash web application that visualizes model performance, portfolio allocations, and trading signals.

---

## 🏗️ How the Pipeline Works

### 1. Stock Universe Selection
The portfolio is diversified across 5 distinct Indian sectors to mitigate risk:
*   **HDFCBANK** (Banking)
*   **TCS** (IT)
*   **SUNPHARMA** (Pharma)
*   **HINDUNILVR** (FMCG)
*   **MARUTI** (Auto)

### 2. Time Series Modeling
Each stock undergoes rigorous forecasting using three diverse methodologies:
*   **ARIMA**: Captures linear dependencies and autocorrelations in stationary data.
*   **Prophet**: Models strong seasonal effects and holiday trends robustly.
*   **LSTM (Long Short-Term Memory)**: A recurrent neural network that learns complex, non-linear dependencies over a 60-day lookback window.

![LSTM Prediction](plots/task3_lstm_HDFCBANK.png)

### 3. Volatility & Portfolio Allocation
Before investing the capital, the system computes the 30-day rolling annualized volatility and fits a GARCH(1,1) model. 

The final portfolio weights are calculated by blending:
1.  **Strategy A**: Weighting based proportionally on the magnitude of the ensemble's positive predicted returns.
2.  **Strategy B**: Inverse-volatility weighting (allocating more capital to safer, less volatile assets).

![Portfolio Allocation](plots/task5_pie_allocation.png)

---

## 💻 Local Installation & Usage

To run this pipeline and the interactive dashboard on your local machine, follow these steps:

### Prerequisites
Make sure you have Python 3.10+ installed.

### 1. Clone the repository
```bash
git clone https://github.com/sarkarkoustubh/Data-Driven-Stock-Analysis-using-Time-Series-Models-on-StockGro.git
cd Data-Driven-Stock-Analysis-using-Time-Series-Models-on-StockGro
```

### 2. Install dependencies
Install all required Python libraries via pip:
```bash
pip install -r requirements.txt
```
*(If you don't have a `requirements.txt`, install them manually:)*
```bash
pip install numpy pandas matplotlib seaborn statsmodels pmdarima prophet tensorflow scikit-learn arch scipy ipywidgets plotly kaleido dash yfinance
```

### 3. Generate Forecasts & Data
Open the Jupyter Notebook and "Run All" cells to download data, train the models, and generate the CSV outputs.
```bash
jupyter notebook capstone_timeseries_2026_FINAL.ipynb
```
*(Note: Training the LSTM models may take a few minutes depending on your hardware).*

### 4. Launch the Interactive Dashboard
Once the notebook completes, it will populate the `outputs/` folder. You can now launch the dashboard:
```bash
python dashboard.py
```
Open your browser and navigate to `http://localhost:8050` to explore the interactive charts!

---

## 📈 StockGro Virtual Trading Integration

This project was built to generate actionable trading signals for the **StockGro** virtual trading platform. 
1. The dashboard outputs an exact "Shares to Buy" integer for each stock based on the ₹10 Lakh virtual capital limit.
2. Trades are executed manually on the StockGro app using these generated allocations.
3. Actual closing prices are fed back into the pipeline after 2 days to compute the Model's real-world **Directional Accuracy** and **P&L**.

![Predictions vs Actual](plots/task8_pred_vs_actual.png)

---
*Disclaimer: This project is for educational and analytical purposes only. It does not constitute financial advice.*
