from kivymd.uix.card import MDCard
from kivy.properties import StringProperty
from kivy.storage.jsonstore import JsonStore

import arabic_reshaper
from bidi.algorithm import get_display

store = JsonStore("progress.json")


class AdhkarCard(MDCard):

    text_ar = StringProperty("")

    def __init__(self, text, count, **kwargs):
        super().__init__(**kwargs)

        self.original_text = text
        self.key = text

        self.total = count
        self.remaining = count

        if store.exists(self.key):
            self.remaining = store.get(self.key)["remaining"]

        self.text_ar = self.ar(text)

        self.update_ui()

    def update_ui(self):

        self.ids.lbl_count.text = f"[size=26]{self.remaining}[/size]"        
        percent = int(
            ((self.total - self.remaining) / self.total) * 100
        )

        self.ids.lbl_percent.text = f"{percent}%"

       
            
        # 5 دوائر فقط
        filled = round(percent / 20)

        progress = []

        for i in range(5):
            if i < filled:
                progress.append("●")
            else:
                progress.append("○")

        # أفقية
        self.ids.lbl_progress.text = "".join(progress)



        self.ids.lbl_progress.theme_text_color = "Custom"

        self.ids.lbl_progress.text_color = (
            0,
            0.7,
            0,
            1
        )

        if self.remaining == 0:

            self.ids.btn_next.text = "ok"

            self.ids.btn_next.disabled = True

            self.md_bg_color = (
                0.88,
                1,
                0.88,
                1
            )

        else:

            self.ids.btn_next.text = "Next"

            self.ids.btn_next.disabled = False

            self.md_bg_color = (
                1,
                1,
                1,
                1
            )

    def click(self, *args):

        if self.remaining > 0:

            self.remaining -= 1

            store.put(
                self.key,
                remaining=self.remaining
            )

            self.update_ui()

    def reset_count(self, *args):

        self.remaining = self.total

        store.put(
            self.key,
            remaining=self.remaining
        )

        self.update_ui()

    def ar(self, text):

        reshaped = arabic_reshaper.reshape(text)

        return get_display(reshaped)