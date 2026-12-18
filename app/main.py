
import socket
import platform
import os

import arabic_reshaper
from bidi.algorithm import get_display

from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.popup import Popup

FONT = os.path.join(os.path.dirname(__file__), "NotoSansArabic.ttf")


def ar(text):
    return get_display(arabic_reshaper.reshape(str(text)))


class RazzaqAI(App):

    def build(self):
        self.title = "RAZZAQ AI"
        Window.clearcolor = (0.04, 0.07, 0.12, 1)

        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        layout.add_widget(Label(
            text=ar("رزاق AI\nمساعد الأمن السيبراني"),
            font_name=FONT,
            font_size=28,
            size_hint_y=0.25
        ))

        self.add_button(layout, "فحص الاتصال", self.check_internet)
        self.add_button(layout, "معلومات Python", self.python_info)
        self.add_button(layout, "نصائح الأمن السيبراني", self.security_tips)

        return layout

    def add_button(self, layout, text, action):
        button = Button(
            text=ar(text),
            font_name=FONT,
            font_size=20,
            size_hint_y=0.18
        )
        button.bind(on_press=action)
        layout.add_widget(button)

    def show_message(self, title, message):
        popup = Popup(
            title=ar(title),
            content=Label(
                text=ar(message),
                font_name=FONT,
                font_size=18
            ),
            size_hint=(0.85, 0.4)
        )
        popup.open()

    def check_internet(self, instance):
        try:
            connection = socket.create_connection(
                ("1.1.1.1", 443), timeout=5
            )
            connection.close()
            self.show_message(
                "فحص الاتصال",
                "الاتصال بالإنترنت يعمل بنجاح!"
            )
        except OSError:
            self.show_message(
                "فحص الاتصال",
                "تعذر الاتصال بالإنترنت."
            )

    def python_info(self, instance):
        self.show_message(
            "معلومات Python",
            "إصدار Python: " + platform.python_version()
        )

    def security_tips(self, instance):
        self.show_message(
            "نصائح الأمن السيبراني",
            "استخدم كلمات مرور قوية\n"
            "فعّل المصادقة الثنائية\n"
            "لا تفتح روابط مجهولة"
        )


if __name__ == "__main__":
    RazzaqAI().run()
