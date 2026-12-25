"""Cards informativos da apresentação pública."""

import theme
import flet as ft


@ft.component
def FeatureCard(icone: ft.IconData, titulo: str, descricao: str):
    hover, set_hover = ft.use_state(False)

    def ao_passar_mouse(e):
        set_hover(str(e.data).lower() == "true")

    return ft.Container(
        col={"xs": 12, "sm": 6, "lg": 4},
        padding=theme.Space.XL,
        bgcolor=theme.CORES["surface-container"],

        border=ft.Border.all(
            2 if hover else 1,
            "#FF00A8" if hover else theme.CORES["outline"],
        ),

        border_radius=theme.Radius.M,

        shadow=[
            ft.BoxShadow(
                blur_radius=20,
                spread_radius=3,
                color="#FF00A8",
                offset=ft.Offset(0, 0),
            ),
            ft.BoxShadow(
                blur_radius=40,
                spread_radius=1,
                color="#D900FF",
                offset=ft.Offset(0, 0),
            ),
        ] if hover else None,

        animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT),

        on_hover=ao_passar_mouse,

        content=ft.Column(
            spacing=theme.Space.M,
            controls=[
                ft.Container(
                    width=44,
                    height=44,
                    alignment=ft.Alignment.CENTER,
                    bgcolor=theme.CORES["surface-input"],
                    border_radius=theme.Radius.S,
                    content=ft.Icon(
                        icone,
                        color="#FF00A8",
                        size=23,
                    ),
                ),
                ft.Text(
                    titulo,
                    style=theme.Text.SUBTITLE,
                    color=theme.CORES["on-surface-strong"],
                ),
                ft.Text(
                    descricao,
                    style=theme.Text.BODY,
                    color=theme.CORES["on-surface-muted"],
                ),
            ],
        ),
    )