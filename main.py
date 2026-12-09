from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout

###dsdsd###
splits = {
    "Tag 1": [
        ("Bankdrücken (Langhantel)", "GymGifs\Tag1\shutterstock_430936051.webp"),
        ("Vorgebeugtes Rudern (Langhantel)", "GymGifs\Tag1\langhantelrudern-obergriff-768x432.webp"),
        ("Einarmiges Rudern (Kurzhantel)", "GymGifs\Tag1\einarmiges-kurzhantel-rudern-vorgebeugt-uebung.webp"),
        ("Schulterdrücken (Kurzhantel)", "GymGifs\Tag1\schulterdruecken_mit_kurzhanteln-stehend.webp"),
        ("Seitheben", "GymGifs\Tag1\kurzhantel-seitheben-im-stehen-768x432.webp"),
        ("Bizepscurls", "GymGifs\Tag1\kurzhantel-bizeps-curls-stehend-uebung.webp"),
        ("Überkopf-Trizeps", "GymGifs\Tag1\kurzhantel-ueberkopf-trizepsdruecken-sitzend-uebung.webp"),
    ],

    "Tag 2": [
        ("Kniebeugen (Langhantel)", "GymGifs\Tag2\sfront_kniebeugen_mit_langhantel.webp"),
        ("Rumänisches Kreuzheben", "GymGifs\Tag2\srumaenisches_kreuzheben_mit_langhantel-1.webp"),
        ("Ausfallschritte (Kurzhantel)", "GymGifs\Tag2\sausfallschritt_kurzhantel_nach_hinten.webp"),
        ("Wadenheben mit Kurzhanteln", "GymGifs\Tag2\kurzhantel-wadenheben-stehend-uebung.webp"),
        ("Crucnhes mit Hanteln", "GymGifs\Tag2\sbauchuebungen_mit_hanteln-crunches_mit_hantel.webp"),
        ("Plank", "GymGifs\Tag2\plank_uebung_mit_zusatzgewicht.webp"),
    ],

    "Tag 3": [
        ("Schrägdrücken (Kurzhantel)", "GymGifs\Tag3\kurzhantel_schraegbankdruecken_steiler.webp"),
        ("Seitheben", "GymGifs\Tag3\kurzhantel-seitheben-im-stehen-768x432.webp"),
        ("Hammer Curls", "GymGifs\Tag3\HammerCurls.webp"),
        ("Trizeps Überkopf", "GymGifs\Tag3\kurzhantel-ueberkopf-trizepsdruecken-sitzend-uebung.webp"),
        ("Weighted Crunches", "GymGifs\Tag3\Muscles-Worked-in-Weighted-Crunches-750x316.webp"),
        ("Vorgebeugtes Rudern", "GymGifs\Tag3\langhantelrudern-obergriff-768x432.webp"),
        ("Russian Twists", "GymGifs\Tag3\klassische-russian-twists-768x432.webp"),
        ("Side Plank", "GymGifs\Tag3\einarmige-planks-uebung.webp"),
    ]
}


class HomeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        title = Label(
            text="Trainingsplan",
            font_size=32,
            size_hint_y=0.2
        )

        layout.add_widget(title)

        for day in splits.keys():
            btn = Button(
                text=day,
                font_size=22,
                size_hint_y=None,
                height=70
            )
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

        main_layout = BoxLayout(
            orientation="vertical"
        )

        title = Label(
            text=self.day,
            font_size=26,
            size_hint_y=None,
            height=60
        )

        main_layout.add_widget(title)

        scroll = ScrollView()

        content = GridLayout(
            cols=1,
            spacing=15,
            padding=15,
            size_hint_y=None
        )

        content.bind(
            minimum_height=content.setter("height")
        )

        for name, image_path in splits[self.day]:

            card = BoxLayout(
                orientation="vertical",
                size_hint_y=None,
                height=320,
                spacing=5
            )

            exercise_label = Label(
                text=name,
                font_size=20,
                size_hint_y=None,
                height=40
            )

            exercise_image = Image(
                source=image_path,
                size_hint_y=None,
                height=250
            )

            card.add_widget(exercise_label)
            card.add_widget(exercise_image)

            content.add_widget(card)

        scroll.add_widget(content)
        main_layout.add_widget(scroll)

        back_btn = Button(
            text="Zurück",
            size_hint_y=None,
            height=60
        )

        back_btn.bind(
            on_release=self.go_back
        )

        main_layout.add_widget(back_btn)

        self.add_widget(main_layout)

    def go_back(self, instance):
        self.manager.current = "home"


class GymApp(App):

    def build(self):

        sm = ScreenManager()

        sm.add_widget(
            HomeScreen(name="home")
        )

        for day in splits.keys():
            sm.add_widget(
                SplitScreen(
                    day=day,
                    name=day
                )
            )

        return sm


if __name__ == "__main__":
    GymApp().run()