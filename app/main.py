import ipaddress
import os
import platform
import socket

import arabic_reshaper
from bidi.algorithm import get_display

from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput

FONT = os.path.join(os.path.dirname(__file__), "NotoSansArabic.ttf")

THREATS = [
    ("Anatsa / TeaBot", "حصان طروادة مصرفي", "قد يستهدف بيانات الدخول والخدمات المصرفية عبر صفحات مزيفة وإساءة استخدام صلاحيات الوصول.", "راجع التطبيقات ومصادرها، وأزل غير الموثوق، واتصل بالبنك إذا أدخلت بياناتك."),
    ("Octo / Coper", "حصان طروادة مصرفي", "يرتبط بسرقة بيانات الدخول وإساءة استخدام صلاحيات إمكانية الوصول.", "أوقف صلاحيات الوصول غير المبررة، واحذف التطبيق المشبوه، وغيّر كلمات المرور من جهاز موثوق."),
    ("Ermac", "حصان طروادة مصرفي", "يستهدف بيانات الاعتماد ومعلومات التطبيقات المالية.", "تجنب ملفات APK المجهولة وافحص التطبيقات ذات الصلاحيات الحساسة."),
    ("Hook", "حصان طروادة مصرفي وتحكم عن بعد", "قد يتيح التفاعل مع الجهاز وسرقة معلومات حساسة.", "راجع خدمات إمكانية الوصول ومسؤولي الجهاز وأزل التطبيقات المجهولة."),
    ("Cerberus", "حصان طروادة مصرفي", "عائلة معروفة باستهداف بيانات الدخول والمعلومات المالية.", "فعّل المصادقة الثنائية واتصل بمصرفك عند الاشتباه بتسرب بيانات."),
    ("Xenomorph", "حصان طروادة مصرفي", "يستهدف بيانات التطبيقات المالية ومعلومات المستخدم.", "حدّث النظام والتطبيقات ولا تثبت من مصادر غير موثوقة."),
    ("Medusa", "حصان طروادة مصرفي", "قد يجمع بيانات حساسة ويستغل صلاحيات الجهاز.", "افحص قائمة التطبيقات والصلاحيات وأزل أي تطبيق مجهول."),
    ("SOVA", "حصان طروادة مصرفي", "يركز على سرقة بيانات الاعتماد ومعلومات التطبيقات المالية.", "غيّر كلمات المرور من جهاز آمن ولا تدخل بياناتك عبر روابط مشبوهة."),
    ("BingoMod", "برمجية مصرفية ومسح بيانات", "ارتبط بسرقة مالية ومحاولات إخفاء الأثر عبر العبث ببيانات الجهاز.", "اتصل بالبنك فوراً عند الاشتباه واستعن بفني موثوق."),
    ("ToxicPanda", "حصان طروادة مصرفي", "يستهدف الحسابات المالية وبيانات الاعتماد.", "راجع نشاط الحسابات المالية واتصل بمزود الخدمة عند وجود معاملات مجهولة."),
    ("TrickMo", "حصان طروادة مصرفي", "قد يستهدف رموز التحقق والمعلومات المالية.", "لا تشارك رموز التحقق واستخدم مصادقة متعددة العوامل."),
    ("Crocodilus", "حصان طروادة مصرفي", "عائلة أندرويد تستهدف المعلومات المالية وبيانات الاعتماد.", "احذف التطبيقات غير المعروفة وغيّر بيانات الدخول من جهاز نظيف."),
    ("SpyNote", "RAT / تجسس على أندرويد", "قد يجمع معلومات من الجهاز عند تثبيته ومنحه صلاحيات خطرة.", "راجع صلاحيات الكاميرا والميكروفون والرسائل وإمكانية الوصول."),
    ("CraxsRat", "RAT / تحكم عن بعد", "برمجية خبيثة قد تستخدم للتجسس والتحكم بجهاز الضحية.", "لا تثبت APK من محادثات مجهولة وراجع تطبيقات إدارة الجهاز."),
    ("GodFather", "حصان طروادة مصرفي", "يستهدف بيانات الدخول والتطبيقات المالية.", "أوقف استخدام التطبيقات المالية على الجهاز المشبوه واتصل بالبنك من جهاز آخر."),
    ("Coyote", "حصان طروادة مصرفي", "يرتبط باستهداف مستخدمي الخدمات المالية وسرقة بياناتهم.", "تحقق من مصدر التطبيقات وفعّل تنبيهات المعاملات."),
    ("Octo2", "حصان طروادة مصرفي", "متغير من عائلة Octo يستهدف بيانات المستخدم والخدمات المالية.", "حدّث التطبيقات وراجع صلاحيات التطبيقات المثبتة حديثاً."),
    ("SharkBot", "حصان طروادة مصرفي", "يستهدف بيانات الاعتماد والمعاملات المالية.", "لا تثبت تطبيقات من روابط الرسائل أو المواقع غير الموثوقة."),
    ("EventBot", "حصان طروادة مصرفي", "ارتبط باستهداف بيانات الدخول والرسائل ذات الصلة بالمصادقة.", "راجع صلاحيات الرسائل وإمكانية الوصول ولا تشارك رموز OTP."),
    ("BlackRock", "حصان طروادة مصرفي", "عائلة أندرويد تستهدف بيانات الدخول والتطبيقات المالية.", "أزل التطبيقات المشبوهة وغيّر كلمات المرور من جهاز آمن."),
    ("Gustuff", "حصان طروادة مصرفي", "يرتبط بالاحتيال المالي واستهداف بيانات المستخدم.", "راقب الحسابات المالية وفعّل المصادقة متعددة العوامل."),
]

# A deliberately small, non-invasive TCP port list for authorized private lab hosts.
LAB_PORTS = [21, 22, 23, 53, 80, 110, 139, 143, 443, 445, 3306, 3389, 8000, 8080, 8443]

def ar(value):
    return get_display(arabic_reshaper.reshape(str(value)))

def font_name():
    return FONT if os.path.isfile(FONT) else "Roboto"

class RazzaqAI(App):
    def build(self):
        self.title = "RAZZAQ AI"
        Window.clearcolor = (0.035, 0.055, 0.09, 1)
        self.root_box = BoxLayout(orientation="vertical", padding=14, spacing=10)
        self.home()
        Window.bind(on_keyboard=self.on_keyboard)
        return self.root_box

    def on_keyboard(self, window, key, *args):
        # زر الرجوع في أندرويد يرسل عادةً الرمز 27.
        if key == 27:
            popup = getattr(self, "active_popup", None)
            if popup is not None:
                popup.dismiss()
                self.active_popup = None
                return True
            if getattr(self, "current_page", "home") != "home":
                self.home()
                return True
        return False

    def label(self, value, size=17, height=70, color=(0.93, 0.96, 1, 1)):
        lbl = Label(text=ar(value), font_name=font_name(), font_size=size,
                    color=color, halign="center", valign="middle",
                    size_hint_y=None, height=height)
        lbl.bind(width=lambda inst, width: setattr(inst, "text_size", (width - 12, None)))
        return lbl

    def button(self, value, callback, height=58):
        b = Button(text=ar(value), font_name=font_name(), font_size=18,
                   size_hint_y=None, height=height,
                   background_normal="", background_color=(0.12, 0.42, 0.66, 1))
        b.bind(on_press=callback)
        return b

    def clear(self):
        self.root_box.clear_widgets()

    def home(self, *_):
        self.current_page = "home"
        self.clear()
        self.root_box.add_widget(self.label("RAZZAQ AI\nمساعد الأمن السيبراني", 25, 112))
        self.root_box.add_widget(self.button("الوضع الدفاعي — دليل التهديدات", self.defense))
        self.root_box.add_widget(self.button("الوضع الهجومي الأخلاقي — مختبر مصرح", self.offense))
        self.root_box.add_widget(self.button("فحص الاتصال بالإنترنت", self.internet))
        self.root_box.add_widget(self.button("معلومات الجهاز و Python", self.info))
        self.root_box.add_widget(self.button("نصائح حماية الهاتف", self.tips))
        self.root_box.add_widget(self.label("الفحص الشبكي محصور بعناوين الشبكات الخاصة وبموافقتك.", 13, 54, (0.7, 0.8, 0.88, 1)))

    def defense(self, *_):
        self.current_page = "defense"
        self.clear()
        self.root_box.add_widget(self.label("الوضع الدفاعي — عائلات التهديدات", 20, 64))
        scroll = ScrollView()
        from kivy.uix.gridlayout import GridLayout
        items = GridLayout(cols=1, spacing=6, size_hint_y=None, padding=4)
        items.bind(minimum_height=items.setter("height"))
        for item in THREATS:
            name, category, summary, advice = item
            b = Button(text=ar(name + "\n" + category), font_name=font_name(),
                       font_size=16, size_hint_y=None, height=76,
                       background_normal="", background_color=(0.08, 0.13, 0.2, 1))
            b.bind(on_press=lambda instance, data=item: self.threat_detail(data))
            items.add_widget(b)
        scroll.add_widget(items)
        self.root_box.add_widget(scroll)
        self.root_box.add_widget(self.button("نصائح الحماية والاستجابة", self.tips, 52))
        self.root_box.add_widget(self.button("رجوع", self.home, 48))

    def threat_detail(self, item):
        name, category, summary, advice = item
        self.message("معلومات التهديد", name + "\n\nالنوع: " + category +
                     "\n\nنبذة: " + summary + "\n\nإجراء دفاعي: " + advice +
                     "\n\nهذه معلومات توعوية وليست نتيجة فحص أو إثبات إصابة.")

    def offense(self, *_):
        self.current_page = "offense"
        self.clear()
        self.root_box.add_widget(self.label("الوضع الهجومي الأخلاقي", 22, 70))
        self.root_box.add_widget(self.label(
            "مختبر مصرح فقط: افحص عنوان IP خاصاً تملكه أو لديك إذن مكتوب بفحصه. "
            "الأداة تتحقق من مجموعة صغيرة من منافذ TCP ولا تستغل الثغرات ولا تخترق الأجهزة.",
            15, 140))
        self.target = TextInput(hint_text=ar("عنوان IP خاص مثل 192.168.1.1"),
                                font_name=font_name(), multiline=False,
                                size_hint_y=None, height=54,
                                foreground_color=(0.08, 0.1, 0.13, 1))
        self.root_box.add_widget(self.target)
        self.root_box.add_widget(self.button("ابدأ فحص المنافذ المحدود", self.scan_private_host))
        self.root_box.add_widget(self.button("ما معنى النتائج؟", self.scan_help))
        self.root_box.add_widget(self.button("رجوع", self.home, 48))

    def scan_private_host(self, *_):
        raw = self.target.text.strip()
        try:
            ip = ipaddress.ip_address(raw)
        except ValueError:
            self.message("عنوان غير صالح", "أدخل عنوان IPv4 أو IPv6 صحيحاً.")
            return
        if not (ip.is_private or ip.is_link_local) or ip.is_loopback or ip.is_multicast or ip.is_unspecified:
            self.message("الفحص مرفوض", "يسمح هذا المختبر بالعناوين الخاصة أو المحلية فقط، وليس بعناوين الإنترنت العامة.")
            return
        self.confirm_scan(str(ip))

    def confirm_scan(self, host):
        box = BoxLayout(orientation="vertical", padding=12, spacing=10)
        box.add_widget(self.label("هل تؤكد أن هذا الجهاز ملكك أو لديك تصريح بفحصه؟", 17, 100, (0.08, 0.1, 0.13, 1)))
        row = BoxLayout(size_hint_y=None, height=50, spacing=8)
        yes = Button(text=ar("نعم، ابدأ الفحص"), font_name=font_name())
        no = Button(text=ar("إلغاء"), font_name=font_name())
        row.add_widget(yes)
        row.add_widget(no)
        box.add_widget(row)
        popup = Popup(title=ar("تأكيد التصريح"), content=box, size_hint=(0.88, 0.42))
        self.active_popup = popup
        popup.bind(on_dismiss=lambda *_: setattr(self, "active_popup", None))
        yes.bind(on_press=lambda *_: (popup.dismiss(), self.run_scan(host)))
        no.bind(on_press=popup.dismiss)
        popup.open()

    def run_scan(self, host):
        opened = []
        for port in LAB_PORTS:
            try:
                sock = socket.socket(socket.AF_INET6 if ":" in host else socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(0.28)
                address = (host, port, 0, 0) if ":" in host else (host, port)
                result = sock.connect_ex(address)
                sock.close()
                if result == 0:
                    opened.append(port)
            except OSError:
                continue
        if opened:
            body = "الجهاز: " + host + "\nالمنافذ التي قبلت الاتصال: " + ", ".join(map(str, opened))
        else:
            body = "الجهاز: " + host + "\nلم يتم العثور على منافذ مفتوحة ضمن قائمة الفحص المحدودة."
        body += "\n\nهذه نتيجة اتصال TCP أولية وليست إثباتاً لوجود ثغرة أو خلو الجهاز من المخاطر."
        self.message("نتيجة فحص المختبر", body)

    def scan_help(self, *_):
        self.message("شرح الفحص", "المنفذ المفتوح يعني أن خدمة ما قبلت اتصال TCP. "
                     "لا يعني ذلك أن الخدمة ضعيفة أو مخترقة. حدّث الخدمة وأغلق المنافذ غير الضرورية، "
                     "ولا تفحص إلا الأجهزة المصرح بها.")

    def internet(self, *_):
        try:
            c = socket.create_connection(("1.1.1.1", 443), timeout=5)
            c.close()
            self.message("فحص الاتصال", "الاتصال بالإنترنت يعمل.")
        except OSError:
            self.message("فحص الاتصال", "تعذر الاتصال. قد تكون المشكلة من الشبكة أو VPN أو DNS.")

    def info(self, *_):
        self.message("معلومات الجهاز", "إصدار Python: " + platform.python_version() +
                     "\nالنظام: " + platform.system() +
                     "\nإصدار النظام: " + platform.release())

    def tips(self, *_):
        self.message("نصائح حماية الهاتف",
            "• ثبّت التطبيقات من المتجر الرسمي.\n"
            "• راجع صلاحيات إمكانية الوصول ومسؤولي الجهاز.\n"
            "• لا تشارك كلمات المرور أو رموز OTP.\n"
            "• حدّث Android والتطبيقات باستمرار.\n"
            "• فعّل Google Play Protect.\n"
            "• عند الاشتباه بسرقة مصرفية، اتصل بالبنك من جهاز موثوق.")

    def message(self, title, body):
        content = BoxLayout(orientation="vertical", padding=12, spacing=8)
        scroll = ScrollView()
        lbl = Label(text=ar(body), font_name=font_name(), font_size=16,
                    color=(0.08, 0.1, 0.13, 1), halign="center",
                    valign="middle", size_hint_y=None)
        lbl.bind(width=lambda inst, width: setattr(inst, "text_size", (width - 20, None)))
        lbl.bind(texture_size=lambda inst, size: setattr(inst, "height", size[1] + 30))
        scroll.add_widget(lbl)
        content.add_widget(scroll)
        close = Button(text=ar("حسناً"), font_name=font_name(), size_hint_y=None, height=48)
        content.add_widget(close)
        popup = Popup(title=ar(title), content=content, size_hint=(0.9, 0.78))
        self.active_popup = popup
        popup.bind(on_dismiss=lambda *_: setattr(self, "active_popup", None))
        close.bind(on_press=popup.dismiss)
        popup.open()

if __name__ == "__main__":
    RazzaqAI().run()
