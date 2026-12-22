import flet as ft
import os

from screens.login import LoginScreen


def main(page: ft.Page):
    page.clean()

    page.window.width = 360
    page.window.height = 700

    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0

    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    LoginScreen(page)


if __name__ == "__main__":
    ft.run(
        main,
        view=ft.AppView.WEB_BROWSER,
        assets_dir="assets",
        port=int(os.environ.get("PORT", 8550)),
    )
