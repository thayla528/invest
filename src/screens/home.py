"""Composição da página pública inicial."""

import theme
from components.home_sections import FeatureSection, HomeFooter, HomeHeader, HomeHero
from components.screen import CompactContext, Screen

import flet as ft


@ft.component
def HomeScreen():
    page = ft.context.page
    compact = ft.use_context(CompactContext)

    def ir_login():
        page.navigate("/login")

    def ir_cadastro():
        page.navigate("/cadastro")

    body = ft.Column(
        expand=True,
        scroll=ft.ScrollMode.AUTO,
        spacing=theme.Space.XXL,
        controls=[
            HomeHeader(ir_login, ir_cadastro, compact),
            ft.Container(
                padding=ft.Padding.symmetric(vertical=theme.Space.XL),
                content=HomeHero(ir_login, ir_cadastro, compact),
            ),
            FeatureSection(),
            HomeFooter(ir_login, ir_cadastro),
        ],
    )
    return Screen("INVEST", body, tab="/", show_appbar=False)
