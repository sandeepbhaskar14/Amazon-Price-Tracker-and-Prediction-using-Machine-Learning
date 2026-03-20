import sqlite3
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from prophet import Prophet

# 1️⃣ Fetch historical prices for a product
def fetch_product_history(product_id, db_path="product_database.db"):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute("""
        SELECT date, price 
        FROM product_prices 
        WHERE product_id = ? 
        ORDER BY date
    """, (product_id,))
    rows = c.fetchall()
    conn.close()

    if not rows:
        print("⚠️ No price history found for this product.")
        return None

    # Convert into DataFrame with Prophet’s required format
    df = pd.DataFrame(rows, columns=["ds", "y"])
    df["ds"] = pd.to_datetime(df["ds"])

    # 🧹 Clean price column
    df["y"] = (
        df["y"]
        .astype(str)                           # ensure string
        .str.replace(r"[^\d.]", "", regex=True)  # remove commas, currency symbols, dots at end
        .astype(float)                         # convert to float
    )

    return df

# 2️⃣ Train Prophet model and forecast future prices
def forecast_prices(df, days=30):
    # Ensure we only keep unique daily prices
    df = df.groupby("ds").mean().reset_index()
    if df.shape[0] < 2:
        print("⚠️ Not enough unique daily records to forecast.")
        return None, None

    if df.shape[0] < 7:
        print("⚠️ Using Linear Regression fallback (too few records for Prophet).")
        from sklearn.linear_model import LinearRegression
        df["t"] = np.arange(len(df))
        X = df[["t"]]
        y = df["y"]

        lr = LinearRegression()
        lr.fit(X, y)

        future_t = np.arange(len(df), len(df)+days).reshape(-1,1)
        preds = lr.predict(future_t)
        future_dates = pd.date_range(df["ds"].iloc[-1] + pd.Timedelta(days=1), periods=days)
        forecast = pd.DataFrame({"ds": future_dates, "yhat": preds})
        return lr, forecast

    # ✅ Enough data → use Prophet
    from prophet import Prophet
    model = Prophet(daily_seasonality=True)
    model.fit(df)
    future = model.make_future_dataframe(periods=days)
    forecast = model.predict(future)
    return model, forecast


# 3️⃣ Plot actual vs predicted prices
def plot_forecast(df, forecast, product_name="Product"):
    plt.figure(figsize=(12, 6))

    # Actual prices
    plt.plot(df["ds"], df["y"], "bo-", label="Actual Price")

    # Predicted prices
    plt.plot(forecast["ds"], forecast["yhat"], "r--", label="Predicted Price")

    # Confidence intervals
    plt.fill_between(
        forecast["ds"],
        forecast["yhat_lower"],
        forecast["yhat_upper"],
        color="pink", alpha=0.3, label="Confidence Interval"
    )

    plt.xlabel("Date")
    plt.ylabel("Price (₹)")
    plt.title(f"Price Prediction for {product_name}")
    plt.legend()
    plt.grid(True)
    plt.show()


# 4️⃣ End-to-end run
def run_price_prediction(product_id, product_name="Product"):
    df = fetch_product_history(product_id)
    print(df)
    if df is None:
        return

    model, forecast = forecast_prices(df, days=30)  # predict 30 days ahead
    if model or forecast:
        plot_forecast(df, forecast, product_name)


# 🧪 Example Run
if __name__ == "__main__":
    product_id = 1   # Example product ID from your DB
    run_price_prediction(product_id, "Samsung Galaxy S24")
