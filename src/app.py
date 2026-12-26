"""Configuração declarativa de rotas e estado responsivo global."""

import theme
from components.screen import CompactContext
from screens.cadastro import CadastroScreen
from screens.home import HomeScreen
from screens.login import LoginScreen

import flet as ft

from screens.esqueci_senha import EsqueciSenhaScreen
from screens.nova_senha import NovaSenhaScreen
ROUTES = [
    ft.Route(component=HomeScreen),
    ft.Route(path="/login", component=LoginScreen),
    ft.Route(path="/cadastro", component=CadastroScreen),
    ft.Route(
        path="/esqueci-senha",
        component=EsqueciSenhaScreen
),
    ft.Route(
        path="/nova-senha",
        component=NovaSenhaScreen
    ),
]


def is_compact(width) -> bool:
    return not width or width < theme.COMPACT_BREAKPOINT


@ft.component
def App():
    page = ft.context.page
    compact, set_compact = ft.use_state(lambda: is_compact(page.width))

    def watch_width():
        def on_resize(e):
            set_compact(is_compact(e.width))

        page.on_resize = on_resize
        return lambda: setattr(page, "on_resize", None)

    ft.use_effect(watch_width, [])
    return CompactContext(compact, lambda: ft.Router(ROUTES, manage_views=True))
