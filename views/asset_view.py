import flet as ft


def create_asset_tab(
    df,
    on_filter_change
):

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
            ft.DataColumn(
                ft.Text(str.upper(col))
            )
            for col in df.columns
        ],

        rows=create_rows(df)
    )

    def handle_filter(e):

        filtered_df = on_filter_change(
            e.control.value
        )

        table_assets.rows.clear()

        table_assets.rows = create_rows(filtered_df)

        table_assets.update()

    filter_input = ft.Container(

        ft.TextField(
            label="종목 검색",
            hint_text="종목명을 입력하세요",
            prefix_icon=ft.Icons.SEARCH,
            on_submit=handle_filter
        )
    )

    return ft.Column(
        expand=True,
        scroll=ft.ScrollMode.ALWAYS,
        controls=[
            filter_input,
            table_assets
        ]
    )