import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="password",
        database="stock_db"
    )

def insert_data(df):
    conn = get_connection()
    cursor = conn.cursor()

    # Clear table to avoid duplicates
    cursor.execute("TRUNCATE TABLE stock_prices")

    query = """
        INSERT INTO stock_prices (Date, Close, lag_1, lag_2, ma_7, ma_30)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    data = [
        (
            row["Date"],
            row["Close"],
            row["lag_1"],
            row["lag_2"],
            row["ma_7"],
            row["ma_30"],
        )
        for _, row in df.iterrows()
    ]

    cursor.executemany(query, data)

    conn.commit()
    cursor.close()
    conn.close()