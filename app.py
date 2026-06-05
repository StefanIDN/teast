from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image


# Beispiel-Daten
splits = {
    "Tag 1": [
        ("Bankdrücken (Langhantel)", "bankdruecken-2.gif"),
        ("Kurzhantel-Press", "gifs/kurzhantel_press.gif"),
        ("Vorgebeugtes Rudern (Langhantel)", "gifs/langhantel_rudern.gif"),
        ("Einarmiges Rudern (Kurzhantel)", "gifs/einarm_rudern.gif"),
        ("Schulterdrücken (Kurzhantel)", "gifs/schulterdruecken.gif"),
        ("Seitheben", "gifs/seitheben.gif"),
        ("Bizepscurls", "gifs/bizeps_curls.gif"),
        ("Überkopf-Trizeps", "gifs/trizeps_ueberkopf.gif"),
    ],

    "Tag 2": [
        ("Kniebeugen (Langhantel)", "gifs/kniebeugen.gif"),
        ("Rumänisches Kreuzheben", "gifs/rumaenisches_kreuzheben.gif"),
        ("Ausfallschritte (Kurzhantel)", "gifs/ausfallschritte.gif"),
        ("Wadenheben mit Kurzhanteln", "gifs/wadenheben.gif"),
        ("Beinheben", "gifs/beinheben.gif"),
        ("Plank", "gifs/plank.gif"),
    ],

    "Tag 3": [
        ("Schrägdrücken (Kurzhantel)", "gifs/schraegdruecken.gif"),
        ("Seitheben", "gifs/seitheben.gif"),
        ("Vorgebeugtes Rudern", "gifs/rudern.gif"),
        ("Hammer Curls", "gifs/hammer_curls.gif"),
        ("Trizeps Überkopf", "gifs/trizeps_ueberkopf.gif"),
        ("Weighted Crunches", "gifs/crunches.gif"),
        ("Russian Twists", "gifs/russian_twists.gif"),
        ("Side Plank", "gifs/side_plank.gif"),
    ]
}


class HomeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cols = 1
        self.size_hint = (0.6, 0.7)
        self.pos_hint = {
            'center_x': 0.5,
            'center_y': 0.5
        }


        layout = BoxLayout(orientation="vertical")

        layout.add_widget(Label(text="Trainingsplan", font_size=32, color="#ffffff"))

        for day in ["Tag 1", "Tag 2", "Tag 3"]:
            btn = Button(text=day, font_size=24)
            btn.bind(on_release=self.open_split)
            layout.add_widget(btn)
            

        self.add_widget(layout)

    def open_split(self, instance):
        self.manager.current = instance.text


class SplitScreen(Screen):
    def __init__(self, day, **kwargs):
        super().__init__(**kwargs)


        

        self.day = day
        self.build_ui()

    def build_ui(self):
        layout = BoxLayout(orientation="vertical")

        layout.add_widget(Label(text=self.day, font_size=30))

        for name, gif in splits[self.day]:
            row = BoxLayout(orientation="horizontal")

            row.add_widget(Label(text=name, font_size=20))
            row.add_widget(Image(source=gif))
            print("Lade:",gif)

            layout.add_widget(row)

        back = Button(text="Zurück")
        back.bind(on_release=self.go_back)
        layout.add_widget(back)

        self.add_widget(layout)


    def go_back(self, instance):
        self.manager.current = "home"


class GymApp(App):
    def build(self):
        sm = ScreenManager()

        sm.add_widget(HomeScreen(name="home"))

        for day in splits.keys():
            sm.add_widget(SplitScreen(day=day, name=day))

        return sm


if __name__ == "__main__":
    GymApp().run()