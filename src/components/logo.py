
"""Exibe o logotipo oficial da Invest com efeito neon."""

import flet as ft


@ft.component
def criar_logo(largura: float = 360, altura: float | None = None):
    hover, set_hover = ft.use_state(False)

    if altura is None:
        altura = largura

    def ao_passar_mouse(e):
        set_hover(str(e.data).lower() == "true")

    return ft.Container(
        content=ft.Image(
            src="images/Í Neon com Gráfico de Crescimento.png",
            width=largura,
            height=altura,
            fit=ft.BoxFit.CONTAIN,
            semantics_label="INVEST — PLANEJE • INVISTA • CONQUISTE",
        ),
        alignment=ft.Alignment.CENTER,
        width=largura,
        height=altura,
        shadow=[
            ft.BoxShadow(
                blur_radius=30,
                spread_radius=4,
                color="#FF00A8",
                offset=ft.Offset(0, 0),
            ),
            ft.BoxShadow(
                blur_radius=50,
                spread_radius=2,
                color="#D900FF",
                offset=ft.Offset(0, 0),
            ),
        ] if hover else None,
        animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
        on_hover=ao_passar_mouse,
    )
