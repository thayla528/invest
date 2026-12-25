
"""Tela de acesso integrada à API de autenticação."""

import asyncio
from dataclasses import replace

import flet as ft
import theme

from components.auth_forms import AuthFrame, LoginCard
from components.screen import Screen
from validation import LoginDraft, validar_login
from services.auth_service import get_login


@ft.component
def LoginScreen():
    page = ft.context.page

    draft, set_draft = ft.use_state(LoginDraft)
    submitted, set_submitted = ft.use_state(False)
    notice, set_notice = ft.use_state("")
    errors = validar_login(draft) if submitted else {}

    def edit(field, value):
        set_draft(
            lambda previous: replace(previous, **{field: value})
        )
        set_notice("")

    def ir_inicio():
        page.navigate("/")

    def ir_cadastro():
        page.navigate("/cadastro")

    async def enviar():
        set_submitted(True)

        erros = validar_login(draft)

        if erros:
            return

        set_notice("Autenticando...")

        resultado = await asyncio.to_thread(get_login, draft)

        if resultado.get("access_token"):
            set_notice("Login realizado com sucesso!")

            # Próxima etapa: armazenar o JWT e navegar para a área autenticada.

        elif resultado.get("erros"):
            set_notice("Verifique os campos informados.")

        else:
            set_notice(
                resultado.get("msg", "Não foi possível realizar o login.")
            )

    def recuperar_senha():
        set_notice(
            "A recuperação será conectada à API após a implementação da rota."
        )

    width = max(280, min((page.width or 540) - 40, 500))

    content = LoginCard(
        draft,
        errors,
        notice,
        width,
        edit,
        enviar,
        recuperar_senha,
        ir_cadastro
    )

    return Screen(
        "Entrar",
        AuthFrame(content, ir_inicio, 116),
        show_appbar=False,
    )
