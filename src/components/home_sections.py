"""Seções em blocos da apresentação pública."""

import theme
from components.botoes import botao_principal, botao_secundario
from components.cards import FeatureCard
from components.logo import criar_logo

import flet as ft



@ft.component
def HomeHeader(on_login, on_signup, compact: bool):
    logo = criar_logo(150, 65)

    actions = ft.Row(
        alignment=ft.MainAxisAlignment.CENTER,
        tight=True,
        spacing=theme.Space.M,
        controls=[
            ft.TextButton(
                content="Entrar",
                on_click=on_login,
                style=ft.ButtonStyle(color=theme.CORES["on-surface"]),
            ),
            botao_principal("Criar minha conta", on_signup),
        ],
    )

    return ft.Container(
        width=float("inf"),
        padding=ft.Padding.only(top=50, bottom=theme.Space.L),
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=theme.Space.L,
            controls=[
                logo,
                actions,
            ],
        ),
    )

@ft.component
def HomeHero(on_login, on_signup, compact: bool):
    hover_logo, set_hover_logo = ft.use_state(False)

    logo = ft.Container(
        padding=15,
        border_radius=theme.Radius.L,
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
        ] if hover_logo else None,
        animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
        on_hover=lambda e: set_hover_logo(str(e.data).lower() == "true"),
        content=criar_logo(250 if compact else 350),
    )

    actions = (
        ft.Column(
            spacing=theme.Space.S,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                botao_principal("Começar agora", on_signup, expand=True),
                botao_secundario("Já tenho uma conta", on_login, expand=True),
            ],
        )
        if compact
        else ft.Row(
            spacing=theme.Space.S,
            controls=[
                botao_principal(
                    "Começar agora",
                    on_signup,
                    icone=ft.Icons.ARROW_FORWARD,
                ),
                botao_secundario("Já tenho uma conta", on_login),
            ],
        )
    )

    copy = ft.Column(
        spacing=theme.Space.L,
        horizontal_alignment=(
            ft.CrossAxisAlignment.CENTER
            if compact
            else ft.CrossAxisAlignment.START
        ),
        controls=[
            ft.Container(
                padding=ft.Padding.symmetric(
                    horizontal=theme.Space.M,
                    vertical=theme.Space.S,
                ),
                border=ft.Border.all(1, theme.CORES["outline"]),
                border_radius=theme.Radius.L,
                content=ft.Text(
                    "FINANÇAS COM MAIS DIREÇÃO",
                    style=theme.Text.LABEL,
                    color=theme.CORES["pink-pastel"],
                ),
            ),
            ft.Text(
                "Seu futuro financeiro começa com estratégia.",
                style=ft.TextStyle(
                    font_family="Inter",
                    size=34 if compact else 48,
                    weight=ft.FontWeight.W_700,
                    height=1.12,
                ),
                color=theme.CORES["on-surface-strong"],
                text_align=(
                    ft.TextAlign.CENTER if compact else ft.TextAlign.LEFT
                ),
            ),
            ft.Text(
                "Organize seus investimentos, acompanhe seu patrimônio e tenha mais controle sobre sua vida financeira em um só lugar.",
                style=theme.Text.BODY,
                color=theme.CORES["on-surface-muted"],
                text_align=(
                    ft.TextAlign.CENTER if compact else ft.TextAlign.LEFT
                ),
            ),
            actions,
        ],
    )

    if compact:
        return ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=theme.Space.L,
            controls=[
                copy,
                logo,
            ],
        )

    return ft.Row(
        spacing=theme.Space.XXL,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(expand=3, content=copy),
            ft.Container(
                expand=2,
                alignment=ft.Alignment.CENTER,
                content=logo,
            ),
        ],
    )
@ft.component
def FeatureSection():
    cards = ft.ResponsiveRow(
        spacing=theme.Space.M,
        run_spacing=theme.Space.M,
        controls=[
            FeatureCard(
                ft.Icons.ACCOUNT_BALANCE_WALLET,
                "Organização financeira",
                "Tenha uma visão mais clara e estruturada da sua vida financeira.",
            ),
            FeatureCard(
                ft.Icons.TRENDING_UP,
                "Acompanhamento de investimentos",
                "Reúna informações sobre seus investimentos em um só lugar.",
            ),
            FeatureCard(
                ft.Icons.FLAG,
                "Planejamento de metas",
                "Transforme objetivos financeiros em planos bem definidos.",
            ),
            FeatureCard(
                ft.Icons.ANALYTICS,
                "Análise de desempenho",
                "Acompanhe sua evolução com informações organizadas.",
            ),
            FeatureCard(
                ft.Icons.MENU_BOOK,
                "Educação financeira",
                "Acesse conteúdos para apoiar decisões mais conscientes.",
            ),
        ],
    )
    return ft.Column(
        spacing=theme.Space.L,
        controls=[
            ft.Text(
                "Mais clareza para cada etapa",
                style=theme.Text.TITLE,
                color=theme.CORES["on-surface-strong"],
            ),
            ft.Text(
                "Ferramentas pensadas para ajudar você a planejar com confiança.",
                style=theme.Text.BODY,
                color=theme.CORES["on-surface-muted"],
            ),
            cards,
        ],
    )




@ft.component
def HomeFooter(on_login, on_signup):
    return ft.Container(
        padding=ft.Padding.only(top=theme.Space.XL, bottom=theme.Space.XL),
        border=ft.Border.only(
            top=ft.BorderSide(1, theme.CORES["outline"])
        ),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                criar_logo(130, 60),
            ],
        ),
    )


