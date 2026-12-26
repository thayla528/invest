
"""Tela de cadastro de uma nova senha."""

import asyncio

import flet as ft
import theme

from components.screen import Screen
from services.auth_service import confirmar_recuperacao_senha


@ft.component
def NovaSenhaScreen():
    page = ft.context.page

    senha, set_senha = ft.use_state("")
    confirmar, set_confirmar = ft.use_state("")
    aviso, set_aviso = ft.use_state("")
    carregando, set_carregando = ft.use_state(False)

    # Recupera o token da URL
    token, set_token = ft.use_state(
        lambda: page.query.to_dict.get("token", "")
    )

    def voltar_login():
        page.navigate("/login")

    async def salvar_senha():
        if len(senha) < 8:
            set_aviso("A senha deve ter pelo menos 8 caracteres.")
            return

        if len(senha) > 128:
            set_aviso("A senha ultrapassa o tamanho permitido.")
            return

        if senha != confirmar:
            set_aviso("As senhas não coincidem.")
            return

        if not token:
            set_aviso("Token de recuperação não encontrado.")
            return

        set_carregando(True)
        set_aviso("Atualizando sua senha...")

        try:
            resultado = await asyncio.to_thread(
                confirmar_recuperacao_senha,
                token,
                senha,
                confirmar
            )

            if resultado.get("sucesso"):
                set_aviso("Senha recuperada com sucesso!")
                set_senha("")
                set_confirmar("")
            else:
                set_aviso(
                    resultado.get(
                        "msg",
                        "Não foi possível atualizar a senha."
                    )
                )

        except Exception:
            set_aviso("Erro ao comunicar com o servidor.")

        finally:
            set_carregando(False)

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
                    "Crie uma nova senha",
                    size=27,
                    weight=ft.FontWeight.BOLD,
                    color=theme.CORES["on-surface-strong"],
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Text(
                    "Escolha uma nova senha para acessar sua conta.",
                    color=theme.CORES["on-surface-muted"],
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.TextField(
                    label="Nova senha",
                    value=senha,
                    password=True,
                    can_reveal_password=True,
                    on_change=lambda e: set_senha(e.control.value),
                    border_color=theme.CORES["outline"],
                ),
                ft.TextField(
                    label="Confirmar nova senha",
                    value=confirmar,
                    password=True,
                    can_reveal_password=True,
                    on_change=lambda e: set_confirmar(e.control.value),
                    border_color=theme.CORES["outline"],
                ),
                ft.Text(
                    aviso,
                    color=theme.CORES["pink-pastel"],
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Button(
                    content="Salvar nova senha",
                    on_click=salvar_senha,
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
        "Nova senha",
        content,
        show_appbar=False,
    )
