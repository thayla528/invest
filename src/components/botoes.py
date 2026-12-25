"""Botões reutilizáveis com realce discreto ao toque e foco."""

from collections.abc import Callable

import theme
import flet as ft


def botao_principal(
    texto: str,
    on_click: Callable,
    *,
    icone: ft.IconData | None = None,
    expand: bool = False,
) -> ft.Control:
    return ft.FilledButton(
        content=texto,
        icon=icone,
        on_click=on_click,
        expand=expand,
        style=ft.ButtonStyle(
            bgcolor=theme.CORES["primary"],
            color=theme.CORES["on-primary"],
            padding=ft.Padding.symmetric(horizontal=theme.Space.XL, vertical=theme.Space.M),
            shape=ft.RoundedRectangleBorder(radius=theme.Radius.M),
            overlay_color=theme.CORES["neon-pink"],
            animation_duration=160,
            text_style=ft.TextStyle(font_family="Inter", weight=ft.FontWeight.W_600),
        ),
    )


def botao_secundario(
    texto: str,
    on_click: Callable,
    *,
    expand: bool = False,
) -> ft.Control:
    return ft.OutlinedButton(
        content=texto,
        on_click=on_click,
        expand=expand,
        style=ft.ButtonStyle(
            color=theme.CORES["on-surface"],
            side=ft.BorderSide(1, theme.CORES["outline"]),
            padding=ft.Padding.symmetric(horizontal=theme.Space.L, vertical=theme.Space.M),
            shape=ft.RoundedRectangleBorder(radius=theme.Radius.M),
            overlay_color=theme.CORES["surface-container"],
            animation_duration=160,
            text_style=ft.TextStyle(font_family="Inter", weight=ft.FontWeight.W_500),
        ),
    )
