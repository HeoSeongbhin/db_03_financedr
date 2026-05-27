import pandas as pd
import FinanceDataReader as fdr


# =========================================================
# region: FinanceDataReader
# =========================================================

def fetch_asset_list():

    print("[INFO] FDR asset 리스트 가져오기 시작")

    kr_stocks = fdr.StockListing("KRX")[["Code", "Name"]]

    kr_stocks["country"] = "KR"
    kr_stocks["type"] = "Stock"

    kr_stocks = kr_stocks[
        ["Code", "Name", "type", "country"]
    ]

    kr_stocks.columns = [
        "ticker",
        "name",
        "type",
        "country"
    ]

    print("[INFO] FDR asset 리스트 가져오기 완료")

    return kr_stocks

def fetch_daily_price(ticker: str):

    print(f"[INFO] FDR daily price 가져오기 시작: {ticker}")

    df = fdr.DataReader(ticker)

    df = df.reset_index()

    df = df[[
        "Date",
        "Open",
        "High",
        "Low",
        "Close",
        "Volume"
    ]]

    df.columns = [
        "date",
        "open",
        "high",
        "low",
        "close",
        "volume"
    ]

    df["ticker"] = ticker

    df = df[[
        "ticker",
        "date",
        "open",
        "high",
        "low",
        "close",
        "volume"
    ]]

    print(f"[INFO] FDR daily price 가져오기 완료: {ticker}")

    return df

# endregion