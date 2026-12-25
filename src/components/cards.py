"""Cards informativos da apresentação pública."""

import theme
import flet as ft


@ft.component
def FeatureCard(icone: ft.IconData, titulo: str, descricao: str):
    return ft.Container(
        col={"xs": 12, "sm": 6, "lg": 4},
        padding=theme.Space.XL,
        bgcolor=theme.CORES["surface-container"],
        border=ft.Border.all(1, theme.CORES["outline"]),
        border_radius=theme.Radius.M,
        content=ft.Column(
            spacing=theme.Space.M,
            controls=[
                ft.Container(
                    width=44,
                    height=44,
                    alignment=ft.Alignment.CENTER,
                    bgcolor=theme.CORES["surface-input"],
                    border_radius=theme.Radius.S,
                    content=ft.Icon(icone, color=theme.CORES["neon-pink"], size=23),
                ),
                ft.Text(titulo, style=theme.Text.SUBTITLE, color=theme.CORES["on-surface-strong"]),
                ft.Text(
                    descricao,
                    style=theme.Text.BODY,
                    color=theme.CORES["on-surface-muted"],
                ),
            ],
        ),
    )
