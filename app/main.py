from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class RazzaqAI(App):

    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        title = Label(
            text="RAZZAQ AI",
            font_size=32,
            bold=True
        )

        subtitle = Label(
            text="مساعدك للأمن السيبراني",
            font_size=20
        )

        button = Button(
            text="فحص أمان المواقع",
            font_size=20
        )

        layout.add_widget(title)
        layout.add_widget(subtitle)
        layout.add_widget(button)

        return layout

RazzaqAI().run()

