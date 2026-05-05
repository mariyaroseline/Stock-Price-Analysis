import matplotlib.pyplot as plt
import seaborn as sns

def run_eda(df):

    # Trend
    plt.figure(figsize=(10,5))
    plt.plot(df["Date"], df["Close"], label="Close")
    plt.plot(df["Date"], df["ma_7"], label="MA 7")
    plt.plot(df["Date"], df["ma_30"], label="MA 30")
    plt.legend()
    plt.title("Stock Trend")

    plt.savefig("outputs/trend.png")
    plt.show()

    # Returns
    df["daily_return"] = df["Close"].pct_change()

    plt.figure()
    sns.histplot(df["daily_return"].dropna(), bins=50)
    plt.title("Returns Distribution")

    plt.savefig("outputs/returns.png")
    plt.show()