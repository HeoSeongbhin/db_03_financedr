import flet as ft
import plotly.express as px
import flet_charts as fch


def create_price_tab(df, assets_df, on_ticker_change):

    # 첫 번째 종목을 기본 선택값으로 사용
    ticker = assets_df["ticker"].iloc[0] if not assets_df.empty else "005930"

    def create_rows(dataframe):
        return [
            ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(str(value)))
                    for value in row
                ]
            )
            for row in dataframe.values
        ]

    def generate_chart_figure(dataframe, ticker_code, ticker_name):
        fig = px.line(
            dataframe.sort_values(by="date"),
            x="date",
            y="close",
            title=f"{ticker_name} ({ticker_code}) 시세",
            template="plotly_dark",
        )

        fig.update_xaxes(
            tickformat="%b %Y",
            tickangle=0,
            nticks=8,
            showgrid=True,
            gridcolor="rgba(255, 255, 255, 0.1)"
        )

        fig.update_layout(
            margin=dict(l=60, r=40, t=70, b=60)
        )

        return fig
    
    table_prices = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("TICKER")),
            ft.DataColumn(ft.Text("DATE")),
            ft.DataColumn(ft.Text("OPEN")),
            ft.DataColumn(ft.Text("HIGH")),
            ft.DataColumn(ft.Text("LOW")),
            ft.DataColumn(ft.Text("CLOSE")),
            ft.DataColumn(ft.Text("VOLUME")),
        ],
        rows=create_rows(df)
    )

    ticker_name = assets_df[assets_df["ticker"] == ticker]["name"].iloc[0]
    chart = fch.PlotlyChart(
        figure=generate_chart_figure(df, ticker, ticker_name)
    )

    def handle_ticker_change(e):
        selected_ticker = e.control.value

        matched_rows = assets_df[assets_df["ticker"] == selected_ticker]
        selected_name = matched_rows["name"].iloc[0]

        new_df = on_ticker_change(selected_ticker)

        table_prices.rows.clear()
        table_prices.rows = create_rows(new_df)

        chart.figure = generate_chart_figure(
            new_df,
            selected_ticker,
            selected_name
        )

        e.page.update()

    dropdown = ft.Dropdown(
        label="종목 선택",
        options=[
            ft.dropdown.Option(
                key=row["ticker"],
                text=f'{row["name"]} ({row["ticker"]})'
            )
            for _, row in assets_df.iterrows()
        ],
        value=ticker,
        on_select=handle_ticker_change,
    )

    return ft.Column(
        expand=True,
        scroll=ft.ScrollMode.ALWAYS,
        controls=[
            ft.Row(
                controls=[
                    ft.Text("종목 선택: "),
                    dropdown,
                ]
            ),
            chart,
            ft.Text(
                "시세 정보",
                size=24,
                weight=ft.FontWeight.BOLD
            ),
            table_prices,
        ]
    )