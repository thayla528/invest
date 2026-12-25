"""Exibe o arquivo oficial sem recorte ou reconstrução."""

import flet as ft


def criar_logo(largura: float = 360) -> ft.Control:
    return ft.Container(
        content=ft.Image(
            src="images/logo_slogan.png?v=2",
            width=largura,
            height=largura,
            fit=ft.BoxFit.CONTAIN,
            semantics_label="INVEST — PLANEJE • INVISTA • CONQUISTE",
        ),
        alignment=ft.Alignment.CENTER,
        width=largura,
        height=largura,
    )
