"""Tela de cadastro integrada à API do Invest."""

import asyncio
from dataclasses import replace

import flet as ft
import theme

from components.auth_forms import AuthFrame, CadastroCard, CadastroProntoCard
from components.screen import Screen
from validation import CadastroDraft, validar_cadastro
from services.auth_service import cadastro

@ft.component
def CadastroScreen():
    page = ft.context.page
    draft, set_draft = ft.use_state(CadastroDraft)
    accepted, set_accepted = ft.use_state(False)
    submitted, set_submitted = ft.use_state(False)
    complete, set_complete = ft.use_state(False)
    errors = validar_cadastro(draft) if submitted else {}
    terms_error = submitted and not accepted

    def edit(field, value):
        set_draft(lambda previous: replace(previous, **{field: value}))

    def ir_inicio():
        page.navigate("/")

    def ir_login():
        page.navigate("/login")

    async def criar_conta():
        set_submitted(True)

        erros = validar_cadastro(draft)

        if erros or not accepted:
            return

        resultado = await asyncio.to_thread(cadastro, draft)

        if resultado.get("user_id"):
            set_complete(True)
        else:
            mensagem = resultado.get(
                "msg",
                "Não foi possível realizar o cadastro."
            )

            page.snack_bar = ft.SnackBar(
                content=ft.Text(mensagem)
            )

            page.snack_bar.open = True
            page.update()

    width = max(280, min((page.width or 660) - 40, 620))
    if complete:
        content = CadastroProntoCard(width, ir_inicio, ir_login)
    else:
        content = CadastroCard(
            draft,
            errors,
            accepted,
            terms_error,
            width,
            edit,
            set_accepted,
            criar_conta,
            ir_login,
        )
    return Screen(
        "Cadastro",
        AuthFrame(content, ir_inicio, 112),
        show_appbar=False,
    )
