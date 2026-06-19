from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager
from kivy.core.text import LabelBase

from screens.home import HomeScreen
from screens.morning import MorningScreen


LabelBase.register(
    name="Arabic",
    fn_regular="assets/fonts/Amiri-Regular.ttf"
)

LabelBase.register(
    name="Symbols",
    fn_regular="assets/fonts/NotoSansSymbols2-Regular.ttf"
)


class AdhkarApp(MDApp):

    def build(self):

        self.theme_cls.primary_palette = "Green"
        self.theme_cls.theme_style = "Light"

        Builder.load_file("kv/home.kv")
        Builder.load_file("kv/widgets.kv")
        Builder.load_file("kv/morning.kv")

        sm = ScreenManager()

        sm.add_widget(
            HomeScreen(
                name="home"
            )
        )

        sm.add_widget(
            MorningScreen(
                name="morning"
            )
        )

        return sm


if __name__ == "__main__":
    AdhkarApp().run()