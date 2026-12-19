
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.togglebutton import ToggleButton
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
from kivy.metrics import dp

Window.clearcolor = (0.05, 0.06, 0.09, 1)

class SkyPixel(App):

    def build(self):
        self.title = "SkyPixel Client"

        root = BoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(10)
        )

        title = Label(
            text="[b]SkyPixel Client[/b]",
            markup=True,
            font_size="28sp",
            size_hint_y=None,
            height=dp(55),
            color=(0.65, 0.48, 1, 1)
        )
        root.add_widget(title)

        self.status = Label(
            text="BEDROCK EDITION | V1.0",
            font_size="13sp",
            size_hint_y=None,
            height=dp(35)
        )
        root.add_widget(self.status)

        scroll = ScrollView()
        self.menu = BoxLayout(
            orientation="vertical",
            spacing=dp(8),
            size_hint_y=None
        )
        self.menu.bind(
            minimum_height=self.menu.setter("height")
        )

        self.section("VISUALS & COMBAT")

        for name in [
            "WallHack",
            "X-Ray",
            "KillAura",
            "FullBright"
        ]:
            self.add_module(name)

        self.section("PERFORMANCE")

        for name in [
            "FPS Boost",
            "Low Graphics",
            "No Particles",
            "No Shadows",
            "Low Render",
            "No Animations"
        ]:
            self.add_module(name)

        scroll.add_widget(self.menu)
        root.add_widget(scroll)

        launch = Button(
            text="LAUNCH MINECRAFT",
            size_hint_y=None,
            height=dp(55),
            background_normal="",
            background_color=(0.45, 0.25, 0.9, 1)
        )
        launch.bind(on_press=self.launch_game)
        root.add_widget(launch)

        return root

    def section(self, name):
        self.menu.add_widget(Label(
            text=name,
            font_size="14sp",
            size_hint_y=None,
            height=dp(35),
            color=(0.65, 0.48, 1, 1)
        ))

    def add_module(self, name):
        button = ToggleButton(
            text=name + "  |  OFF",
            size_hint_y=None,
            height=dp(48),
            background_normal="",
            background_down="",
            background_color=(0.12, 0.14, 0.19, 1)
        )

        def toggle(instance, state):
            active = state == "down"
            instance.text = name + (
                "  |  ON" if active else "  |  OFF"
            )
            instance.background_color = (
                (0.45, 0.25, 0.9, 1)
                if active else
                (0.12, 0.14, 0.19, 1)
            )

        button.bind(state=toggle)
        self.menu.add_widget(button)

    def launch_game(self, instance):
        try:
            from jnius import autoclass

            Activity = autoclass(
                "org.kivy.android.PythonActivity"
            )
            activity = Activity.mActivity

            intent = activity.getPackageManager(
            ).getLaunchIntentForPackage(
                "com.mojang.minecraftpe"
            )

            if intent:
                activity.startActivity(intent)
            else:
                self.status.text = "Minecraft not found"

        except Exception:
            self.status.text = "Launch unavailable"

SkyPixel().run()
