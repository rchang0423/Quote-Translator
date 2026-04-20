import flet as ft

def main(page: ft.Page):
    page.title = "Quote Translator"
    page.padding = 15
    page.window.height = 775
    page.window.width = 1100
    page.bgcolor = ft.Colors.AMBER_50
    page.scroll = ft.ScrollMode.AUTO

    translations = {
        "English": "A lion doesn't concern itself with the opinion of sheep.",
        "Spanish": "A un león no le importa lo que piensen las ovejas.",
        "French": "Un lion ne se soucie guère de ce que pensent les moutons.",
    }

    #quote
    quote_display = ft.Text(
        translations["English"] + " - Tywin Lannister",
        size=18,
        color=ft.Colors.RED_900
    )

    def on_language_change(e):
        quote_display.value = translations[e.control.value] + " - Tywin Lannister"
        quote_display.update()

    language_selector = ft.RadioGroup(
        on_change=on_language_change,
        content=ft.Column(
            controls=[
                ft.Radio(value="English", label="English (Original)"),
                ft.Radio(value="Spanish", label="Spanish"),
                ft.Radio(value="French", label="French"),
            ]
        ),
    )
    language_selector.value = "English"

    #image
    tywin_image = ft.Image(
        src="images/tywin.jpg",
        width=450,
        height=350,
        fit=ft.BoxFit.CONTAIN,
    )

    #layout
    page.add(
        ft.Row(
            controls=[ft.Text("Quote Translator", size=30, weight=ft.FontWeight.BOLD, color=ft.Colors.RED_900)],
            alignment=ft.MainAxisAlignment.CENTER,
        ),
        ft.Container(height=20),
        ft.Text("Quote:", weight=ft.FontWeight.BOLD, color=ft.Colors.RED_900),
        quote_display,
        ft.Container(height=20),
        ft.Row(
            controls=[tywin_image],
            alignment=ft.MainAxisAlignment.CENTER,
        ),
        ft.Container(height=20),
        ft.Text("Select Language:", weight=ft.FontWeight.BOLD, color=ft.Colors.RED_900),
        language_selector,
    )

ft.run(main)