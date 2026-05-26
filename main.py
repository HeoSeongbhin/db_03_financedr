import flet as ft
import duckdb
import pandas as pd
import FinanceDataReader as fdr

# =========================================================
# region: DuckDB Database Operations
# =========================================================

def create_table(con):

    print("[INFO] DuckDB 테이블 생성 시작")

    query = """
    CREATE TABLE IF NOT EXISTS asset (
        ticker VARCHAR NOT NULL PRIMARY KEY,
        name VARCHAR,
        type VARCHAR,
        country VARCHAR
    );
    """

    con.execute(query)

    print("[INFO] DuckDB 테이블 생성 완료")


def get_assets_count(con):

    return con.execute(
        "SELECT COUNT(*) FROM asset"
    ).fetchone()[0]


def save_assets(con, df):

    print("[INFO] asset 저장 시작")

    con.execute(
        "INSERT OR IGNORE INTO asset SELECT * FROM df"
    )

    print("[INFO] asset 저장 완료")


def find_assets_by_keyword(con, keyword):

    if not keyword or not keyword.strip():

        return con.execute("""
            SELECT *
            FROM asset
            ORDER BY country, name
            LIMIT 200
        """).df()

    query = """
        SELECT *
        FROM asset
        WHERE name ILIKE ?
        OR ticker ILIKE ?
        LIMIT 200
    """

    search_str = f"%{keyword}%"

    return con.execute(
        query,
        [search_str, search_str]
    ).df()

# endregion


# =========================================================
# region: FinanceDataReader
# =========================================================

def fetch_asset_list():

    print("[INFO] FDR asset 리스트 가져오기 시작")

    kr_stocks = fdr.StockListing('KRX')[['Code', 'Name']]

    kr_stocks['country'] = 'KR'
    kr_stocks['type'] = 'Stock'

    kr_stocks = kr_stocks[
        ['Code', 'Name', 'type', 'country']
    ]

    kr_stocks.columns = [
        'ticker',
        'name',
        'type',
        'country'
    ]

    print("[INFO] FDR asset 리스트 가져오기 완료")

    return kr_stocks

# endregion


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

# endregion


# =========================================================
# region: Main
# =========================================================

def main(page: ft.Page):

    page.title = "Finance Database"

    page.window.width = 900
    page.window.height = 600

    page.scroll = ft.ScrollMode.ADAPTIVE

    con = duckdb.connect("data/finance.db")

    create_table(con)

    add_all_assets(con)

    df = find_assets_by_keyword(con, None)

    def create_rows(df):

        return [
            ft.DataRow(
                cells=[
                    ft.DataCell(
                        ft.Text(str(value))
                    )
                    for value in row
                ]
            )
            for row in df.values
        ]


    table_assets = ft.DataTable(

        columns=[
            ft.DataColumn(ft.Text(str.upper(col)))
            for col in df.columns
        ],

        rows=create_rows(df)
    )


    def on_filter_change(e):

        filtered_df = find_assets_by_keyword(
            con,
            e.control.value
        )

        table_assets.rows.clear()

        table_assets.rows = create_rows(filtered_df)

        page.update()


    filter_input = ft.Container(

        ft.TextField(
            label="종목 검색",
            hint_text="종목명을 입력하세요",
            prefix_icon=ft.Icons.SEARCH,
            on_submit=on_filter_change
        )
    )

    # region [탭]

    tab_assets = ft.Column(
        expand=True,
        scroll=ft.ScrollMode.ALWAYS,
        controls=[
            filter_input,
            table_assets
        ]
    )

    tab_accounts = ft.Text("계좌")
    tab_holdings = ft.Text("보유")
    tab_prices = ft.Text("시세")
    tab_join = ft.Text("Join")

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

