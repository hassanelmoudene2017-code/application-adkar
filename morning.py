import json

from kivymd.uix.screen import MDScreen

from screens.widgets import AdhkarCard


class MorningScreen(MDScreen):

    def on_enter(self):

        self.ids.adhkar_box.clear_widgets()

        with open(
            "data/adhkar.json",
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

        for item in data["morning"]:

            card = AdhkarCard(

                text=item["text"],

                count=item["count"]

            )

            self.ids.adhkar_box.add_widget(card)