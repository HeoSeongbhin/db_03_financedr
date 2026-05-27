import flet as ft


def create_join_tab(df):

    return ft.Column(
        expand=True,
        controls=[
            ft.Text(
                "JOIN 결과",
                size=24,
                weight=ft.FontWeight.BOLD
            ),

            ft.DataTable(
                columns=[
                    ft.DataColumn(ft.Text("TICKER")),
                    ft.DataColumn(ft.Text("NAME")),
                    ft.DataColumn(ft.Text("QUANTITY")),
                    ft.DataColumn(ft.Text("AVG_BUY_PRICE")),
                ],

                rows=[
                    ft.DataRow(
                        cells=[
                            ft.DataCell(ft.Text(str(value)))
                            for value in row
                        ]
                    )
                    for row in df.values
                ]
            )
        ]
    )