
"""Tela de solicitação de recuperação de senha."""

import asyncio

import flet as ft
import theme

from components.screen import Screen
from services.auth_service import solicitar_recuperacao_senha


@ft.component
def EsqueciSenhaScreen():
    page = ft.context.page

    email, set_email = ft.use_state("")
    aviso, set_aviso = ft.use_state("")
    carregando, set_carregando = ft.use_state(False)

    def voltar_login():
        page.navigate("/login")

    async def enviar():
        if not email.strip() or "@" not in email or "." not in email:
            set_aviso("Informe um e-mail válido.")
            return

        set_carregando(True)
        set_aviso("Enviando solicitação...")

        resultado = await asyncio.to_thread(
            solicitar_recuperacao_senha,
            email
        )

        set_carregando(False)
        set_aviso(
            resultado.get(
                "msg",
                "Não foi possível processar a solicitação."
            )
        )

    content = ft.Container(
        width=460,
        padding=25,
        border_radius=theme.Radius.L,
        bgcolor=theme.CORES["surface-container"],
        content=ft.Column(
            spacing=theme.Space.L,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Icon(
                    ft.Icons.LOCK_RESET,
                    size=48,
                    color=theme.CORES["pink-pastel"],
                ),
                ft.Text(
                    "Recuperar senha",
                    size=27,
                    weight=ft.FontWeight.BOLD,
                    color=theme.CORES["on-surface-strong"],
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Text(
                    "Informe o e-mail cadastrado na sua conta. "
                    "Enviaremos instruções para criar uma nova senha.",
                    color=theme.CORES["on-surface-muted"],
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.TextField(
                    label="E-mail",
                    value=email,
                    on_change=lambda e: set_email(e.control.value),
                    keyboard_type=ft.KeyboardType.EMAIL,
                    prefix_icon=ft.Icons.EMAIL_OUTLINED,
                    border_color=theme.CORES["outline"],
                ),
                ft.Text(
                    aviso,
                    color=theme.CORES["pink-pastel"],
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Button(
                    content="Enviar instruções",
                    on_click=enviar,
                    disabled=carregando,
                    bgcolor=theme.CORES["primary"],
                    color=theme.CORES["on-primary"],
                    expand=True,
                ),
                ft.TextButton(
                    content="Voltar para o login",
                    on_click=voltar_login,
                ),
            ],
        ),
    )

    return Screen(
        "Recuperar senha",
        content,
        show_appbar=False,
    )
