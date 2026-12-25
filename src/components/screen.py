"""Shell reutilizável das rotas, com safe area e largura máxima."""

from collections.abc import Callable
from dataclasses import dataclass

import theme
import flet as ft

CompactContext = ft.create_context(True)


@dataclass(frozen=True)
class Tab:
    path: str
    label: str
    icon: ft.IconData
    selected_icon: ft.IconData


TABS = [Tab("/", "Início", ft.Icons.HOME_OUTLINED, ft.Icons.HOME)]


@dataclass(frozen=True)
class PrimaryAction:
    label: str
    icon: ft.IconData
    on_click: Callable


@ft.component
def Screen(
    title: str,
    body: ft.Control,
    *,
    tab: str | None = None,
    actions: list[ft.Control] | None = None,
    primary: PrimaryAction | None = None,
    modal: bool = False,
    show_appbar: bool = True,
):
    compact = ft.use_context(CompactContext)
    page = ft.context.page
    tab_index = next((i for i, item in enumerate(TABS) if item.path == tab), None)
    show_tabs = tab_index is not None and len(TABS) > 1

    def go_to_tab(e):
        page.navigate(TABS[e.control.selected_index].path)

    content = ft.SafeArea(
        expand=True,
        content=ft.Container(
            expand=True,
            alignment=ft.Alignment.TOP_CENTER,
            padding=ft.Padding.symmetric(horizontal=theme.Space.L),
            content=ft.Container(
                content=body,
                max_width=theme.MAX_CONTENT_WIDTH,
                expand=True,
            ),
        ),
    )
    bar_actions = list(actions or [])
    if primary and not compact:
        bar_actions.append(
            ft.FilledButton(primary.label, icon=primary.icon, on_click=primary.on_click)
        )

    return ft.View(
        route="/" if tab_index is not None else ft.use_view_path(),
        can_pop=True,
        fullscreen_dialog=modal,
        padding=0,
        spacing=0,
        bgcolor=theme.CORES["surface"],
        appbar=(
            ft.AppBar(
                title=ft.Text(title, color=theme.CORES["on-surface-strong"]),
                bgcolor=theme.CORES["surface"],
                actions=bar_actions,
            )
            if show_appbar
            else None
        ),
        navigation_bar=(
            ft.NavigationBar(
                selected_index=tab_index,
                destinations=[
                    ft.NavigationBarDestination(
                        icon=item.icon,
                        selected_icon=item.selected_icon,
                        label=item.label,
                    )
                    for item in TABS
                ],
                on_change=go_to_tab,
            )
            if show_tabs and compact
            else None
        ),
        controls=[content],
    )
