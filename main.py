import flet as ft

from views.asset_view import create_asset_tab
from views.account_view import create_account_tab
from views.holding_view import create_holding_tab
from views.price_view import create_price_tab
from views.join_view import create_join_tab

from repository import (
    get_connection,
    find_assets_by_keyword,
)

from service import (
    initialize,
    get_accounts,
    get_holdings,
    get_join_data,
    get_daily_price,
    add_daily_price,
    get_assets_for_dropdown,
)

# =========================================================
# region: Main
# =========================================================

def main(page: ft.Page):

    page.title = "Finance Database"

    page.window.width = 900
    page.window.height = 600

    page.scroll = ft.ScrollMode.ADAPTIVE

    con = get_connection()

    initialize(con)
    add_daily_price(con, "005930")

    df = find_assets_by_keyword(con, None)
    accounts_df = get_accounts(con)
    holdings_df = get_holdings(con)
    join_df = get_join_data(con)
    price_df = get_daily_price(
        con,
        "005930"
    )
    assets_for_dropdown_df = get_assets_for_dropdown(con)

    def filter_assets(keyword):
        return find_assets_by_keyword(con, keyword)

    def change_price_ticker(ticker):
        add_daily_price(con, ticker)
        return get_daily_price(con, ticker)
    
    tab_assets = create_asset_tab(
        df,
        filter_assets
    )

    tab_accounts = create_account_tab(accounts_df)
    tab_holdings = create_holding_tab(holdings_df)
    tab_prices = create_price_tab(
        price_df,
        assets_for_dropdown_df,
        change_price_ticker
    )
    tab_join = create_join_tab(join_df)

    tabs = ft.Tabs(
        length=5,
        expand=True,
        content=ft.Column(
            expand=True,
            controls=[
                ft.TabBar(
                    tabs=[
                        ft.Tab(label="종목", icon=ft.Icons.MONETIZATION_ON_OUTLINED),
                        ft.Tab(label="계좌", icon=ft.Icons.SAVINGS_OUTLINED),
                        ft.Tab(label="보유", icon=ft.Icons.FAVORITE_BORDER_OUTLINED),
                        ft.Tab(label="시세", icon=ft.Icons.CANDLESTICK_CHART_OUTLINED),
                        ft.Tab(label="Join", icon=ft.Icons.JOIN_LEFT_OUTLINED),
                    ]
                ),
                ft.TabBarView(
                    expand=True,
                    controls=[
                        tab_assets,
                        tab_accounts,
                        tab_holdings,
                        tab_prices,
                        tab_join,
                    ],
                ),
            ],
        ),
    )

    page.add(tabs)
# endregion

if __name__ == "__main__":
    ft.run(main)

