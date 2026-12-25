"""Composições compartilhadas das telas públicas de acesso."""

import theme
from components.botoes import botao_principal
from components.campos import campo_texto
from components.logo import criar_logo
from validation import CadastroDraft, LoginDraft

import flet as ft


@ft.component
def AuthFrame(content: ft.Control, on_home, largura_logo: float):
    return ft.Column(
        expand=True,
        scroll=ft.ScrollMode.AUTO,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=theme.Space.L,
        controls=[
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    criar_logo(largura_logo),
                    ft.TextButton(
                        content="Página inicial",
                        icon=ft.Icons.ARROW_BACK,
                        on_click=on_home,
                        style=ft.ButtonStyle(color=theme.CORES["on-surface-muted"]),
                    ),
                ],
            ),
            ft.Container(
                expand=True,
                alignment=ft.Alignment.TOP_CENTER,
                padding=ft.Padding.symmetric(vertical=theme.Space.L),
                content=content,
            ),
        ],
    )


@ft.component
def LoginCard(
    draft: LoginDraft,
    errors: dict[str, str],
    notice: str,
    width: float,
    on_edit,
    on_submit,
    on_forgot,
    on_signup,
):
    controls = [
        ft.Text(
            "Bem-vindo de volta",
            style=theme.Text.TITLE,
            color=theme.CORES["on-surface-strong"],
            text_align=ft.TextAlign.CENTER,
        ),
        ft.Text(
            "Entre para continuar sua jornada financeira.",
            style=theme.Text.BODY,
            color=theme.CORES["on-surface-muted"],
            text_align=ft.TextAlign.CENTER,
        ),
        campo_texto(
            "E-mail",
            draft.email,
            lambda e: on_edit("email", e.control.value),
            erro=errors.get("email"),
            teclado=ft.KeyboardType.EMAIL,
            autofocus=True,
        ),
        campo_texto(
            "Senha",
            draft.password,
            lambda e: on_edit("password", e.control.value),
            erro=errors.get("password"),
            senha=True,
            teclado=ft.KeyboardType.VISIBLE_PASSWORD,
        ),
        ft.Row(
            alignment=ft.MainAxisAlignment.END,
            controls=[ft.TextButton(content="Esqueci minha senha", on_click=on_forgot)],
        ),
        botao_principal("Entrar", on_submit, expand=True),
    ]
    if notice:
        controls.append(
            ft.Text(
                notice,
                style=theme.Text.LABEL,
                color=theme.CORES["pink-pastel"],
                text_align=ft.TextAlign.CENTER,
            )
        )
    controls.append(
        ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            wrap=True,
            controls=[
                ft.Text(
                    "Ainda não possui uma conta?",
                    style=theme.Text.LABEL,
                    color=theme.CORES["on-surface-muted"],
                ),
                ft.TextButton(content="Cadastre-se", on_click=on_signup),
            ],
        )
    )
    return ft.Container(
        width=width,
        padding=theme.Space.XL,
        bgcolor=theme.CORES["surface-container"],
        border=ft.Border.all(1, theme.CORES["outline"]),
        border_radius=theme.Radius.L,
        content=ft.Column(
            spacing=theme.Space.L,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=controls,
        ),
    )


@ft.component
def CadastroFields(draft: CadastroDraft, errors: dict[str, str], on_edit):
    fields = [
        ("Nome completo", "nome", draft.nome, None, False),
        ("CPF", "cpf", draft.cpf, ft.KeyboardType.NUMBER, False),
        ("E-mail", "email", draft.email, ft.KeyboardType.EMAIL, False),
        ("Telefone com DDD", "telefone", draft.telefone, ft.KeyboardType.PHONE, False),
        ("Senha (mínimo 8 caracteres)", "senha", draft.senha, ft.KeyboardType.VISIBLE_PASSWORD, True),
        ("Confirmar senha", "confirmar_senha", draft.confirmar_senha, ft.KeyboardType.VISIBLE_PASSWORD, True),
    ]
    return ft.ResponsiveRow(
        spacing=theme.Space.M,
        run_spacing=theme.Space.S,
        controls=[
            campo_texto(
                label,
                value,
                lambda e, field=name: on_edit(field, e.control.value),
                erro=errors.get(name),
                teclado=keyboard or ft.KeyboardType.TEXT,
                senha=password,
                autofocus=name == "nome",
                col={"xs": 12, "md": 6},
            )
            for label, name, value, keyboard, password in fields
        ],
    )


@ft.component
def TermsAcceptance(accepted: bool, show_error: bool, on_accept):
    controls = [
        ft.Row(
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Checkbox(
                    value=accepted,
                    on_change=lambda e: on_accept(bool(e.control.value)),
                    active_color=theme.CORES["primary"],
                ),
                ft.Container(
                    expand=True,
                    content=ft.Text(
                        "Li e aceito os termos e a política de privacidade.",
                        style=theme.Text.LABEL,
                        color=theme.CORES["on-surface"],
                    ),
                ),
            ],
        )
    ]
    if show_error:
        controls.append(
            ft.Text(
                "É necessário aceitar os termos para continuar.",
                style=theme.Text.LABEL,
                color=theme.CORES["brand-red-bright"],
            )
        )
    return ft.Column(spacing=theme.Space.XS, controls=controls)


@ft.component
def CadastroCard(
    draft: CadastroDraft,
    errors: dict[str, str],
    accepted: bool,
    terms_error: bool,
    width: float,
    on_edit,
    on_accept,
    on_submit,
    on_login,
):
    return ft.Container(
        width=width,
        padding=theme.Space.XL,
        bgcolor=theme.CORES["surface-container"],
        border=ft.Border.all(1, theme.CORES["outline"]),
        border_radius=theme.Radius.L,
        content=ft.Column(
            spacing=theme.Space.L,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Text(
                    "Crie sua conta",
                    style=theme.Text.TITLE,
                    color=theme.CORES["on-surface-strong"],
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Text(
                    "Preencha seus dados para começar.",
                    style=theme.Text.BODY,
                    color=theme.CORES["on-surface-muted"],
                    text_align=ft.TextAlign.CENTER,
                ),
                CadastroFields(draft, errors, on_edit),
                TermsAcceptance(accepted, terms_error, on_accept),
                botao_principal("Criar conta", on_submit, expand=True),
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    wrap=True,
                    controls=[
                        ft.Text(
                            "Já possui uma conta?",
                            style=theme.Text.LABEL,
                            color=theme.CORES["on-surface-muted"],
                        ),
                        ft.TextButton(content="Entrar", on_click=on_login),
                    ],
                ),
            ],
        ),
    )


@ft.component
def CadastroProntoCard(width: float, on_home, on_login):
    return ft.Container(
        width=width,
        padding=theme.Space.XXL,
        bgcolor=theme.CORES["surface-container"],
        border=ft.Border.all(1, theme.CORES["outline"]),
        border_radius=theme.Radius.L,
        content=ft.Column(
            tight=True,
            spacing=theme.Space.L,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(
                    ft.Icons.MARK_EMAIL_READ_OUTLINED,
                    size=44,
                    color=theme.CORES["neon-pink"],
                ),
                ft.Text(
                    "Próxima etapa: verificar seu e-mail",
                    style=theme.Text.TITLE,
                    color=theme.CORES["on-surface-strong"],
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Text(
                    "Os campos foram validados neste dispositivo. Nenhuma conta foi enviada ou criada ainda; a integração será feita usando as rotas existentes da API.",
                    style=theme.Text.BODY,
                    color=theme.CORES["on-surface-muted"],
                    text_align=ft.TextAlign.CENTER,
                ),
                botao_principal("Voltar ao início", on_home),
                ft.TextButton(content="Ir para entrar", on_click=on_login),
            ],
        ),
    )
