"""Paleta oficial e tokens visuais do INVEST."""

import flet as ft

CORES = {
    "primary": "#C80064",
    "on-primary": "#FFFFFF",
    "neon-pink": "#FF007F",
    "precision-red": "#C00014",
    "brand-red": "#E50924",
    "brand-red-bright": "#FF263F",
    "pink-pastel": "#F9A8B1",
    "surface": "#030303",
    "surface-container": "#0D0D0D",
    "surface-input": "#141414",
    "on-surface": "#E5E2E1",
    "on-surface-strong": "#FFFFFF",
    "on-surface-muted": "#A0A0A0",
    "outline": "#282828",
    "outline-glow": "#FF007F",
}

SEED = CORES["primary"]


class Space:
    XS = 4
    S = 8
    M = 12
    L = 16
    XL = 24
    XXL = 32
    XXXL = 48


class Radius:
    S = 8
    M = 12
    L = 16


class Text:
    DISPLAY = ft.TextStyle(font_family="Inter", size=42, weight=ft.FontWeight.W_700)
    TITLE = ft.TextStyle(font_family="Inter", size=22, weight=ft.FontWeight.W_600)
    SUBTITLE = ft.TextStyle(font_family="Inter", size=16, weight=ft.FontWeight.W_600)
    BODY = ft.TextStyle(font_family="Inter", size=15)
    LABEL = ft.TextStyle(font_family="Inter", size=13)


MAX_CONTENT_WIDTH = 1080
COMPACT_BREAKPOINT = 600


def build_theme() -> ft.Theme:
    return ft.Theme(color_scheme_seed=SEED)


def build_dark_theme() -> ft.Theme:
    return ft.Theme(color_scheme_seed=SEED)
