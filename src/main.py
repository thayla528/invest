import logging

import theme
from app import App

import flet as ft

LOG_LEVEL = logging.INFO
logging.basicConfig(format="%(levelname)s %(name)s: %(message)s")
logging.getLogger("app").setLevel(LOG_LEVEL)


def main(page: ft.Page):
    page.title = "INVEST"
    page.bgcolor = theme.CORES["surface"]
    page.theme_mode = ft.ThemeMode.DARK
    page.window.width = 400
    page.window.height = 800
    page.theme = theme.build_theme()
    page.dark_theme = theme.build_dark_theme()
    page.render_views(App)


ft.run(main, assets_dir="assets")
