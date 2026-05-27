import duckdb


# =========================================================
# region: DuckDB Repository
# =========================================================

def get_connection():

    return duckdb.connect("data/finance.db")


def create_asset_table(con):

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

def insert_sample_accounts(con):
    query = """
    INSERT OR IGNORE INTO account
    VALUES
        (1, 'ISA', '한국투자증권'),
        (2, '연금저축', '미래에셋증권');
    """
    con.execute(query)


def find_all_accounts(con):
    return con.execute("""
        SELECT *
        FROM account
        ORDER BY account_id
    """).df()

def insert_sample_holdings(con):
    query = """
    INSERT OR IGNORE INTO holding
    VALUES
        ('005930', 1, 10, 70000),
        ('000660', 1, 5, 120000);
    """
    con.execute(query)


def find_all_holdings(con):
    return con.execute("""
        SELECT *
        FROM holding
        ORDER BY ticker, account_id
    """).df()

def find_join_data(con):
    query = """
    SELECT
        h.ticker,
        a.name,
        h.quantity,
        h.avg_buy_price
    FROM holding h
    JOIN asset a
        ON h.ticker = a.ticker
    ORDER BY h.ticker
    """

    return con.execute(query).df()

def save_daily_price(con, df):

    print("[INFO] daily_price 저장 시작")

    con.execute(
        """
        INSERT OR REPLACE INTO daily_price
        SELECT * FROM df
        """
    )

    print("[INFO] daily_price 저장 완료")

def find_daily_price_by_ticker(
    con,
    ticker
):

    query = """
    SELECT *
    FROM daily_price
    WHERE ticker = ?
    ORDER BY date DESC
    LIMIT 30
    """

    return con.execute(
        query,
        [ticker]
    ).df()

def find_assets_for_dropdown(con):
    return con.execute("""
        SELECT ticker, name
        FROM asset
        ORDER BY name
        LIMIT 200
    """).df()
# endregion