import flet as ft


def create_account_tab(df):

    return ft.Column(
        expand=True,
        controls=[
            ft.Text(
                "계좌 목록",
                size=24,
                weight=ft.FontWeight.BOLD
            ),

            ft.DataTable(
                columns=[
                    ft.DataColumn(ft.Text("ACCOUNT_ID")),
                    ft.DataColumn(ft.Text("ACCOUNT_NAME")),
                    ft.DataColumn(ft.Text("BROKERAGE")),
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