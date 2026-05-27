import repository as repo

from repository import (
    get_assets_count,
    save_assets,
    save_daily_price,
)

from data_source import (
    fetch_asset_list,
    fetch_daily_price,
)


# =========================================================
# region: Service
# =========================================================

def add_all_assets(con):

    count = get_assets_count(con)

    if count <= 0:

        df = fetch_asset_list()

        save_assets(con, df)

    else:

        print(f"[INFO] 종목 데이터 개수: {count}")

def add_sample_accounts(con):
    repo.insert_sample_accounts(con)

def initialize(con):
    add_all_assets(con)
    add_sample_accounts(con)
    add_sample_holdings(con)

def get_accounts(con):
    return repo.find_all_accounts(con)

def add_sample_holdings(con):
    repo.insert_sample_holdings(con)


def get_holdings(con):
    return repo.find_all_holdings(con)

def get_join_data(con):
    return repo.find_join_data(con)

def add_daily_price(con, ticker):
    df = fetch_daily_price(ticker)
    save_daily_price(con, df)

def get_daily_price(con, ticker):
    return repo.find_daily_price_by_ticker(con, ticker)

def get_assets_for_dropdown(con):
    return repo.find_assets_for_dropdown(con)
# endregion