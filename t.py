from turtle import Screen
from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.gridlayout import GridLayout
from kivy.uix.image import Image
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.clock import Clock
from kivy.uix.widget import Widget 
from kivy.uix.boxlayout import BoxLayout



class WelcomeView(GridLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cols = 1
        self.size_hint = (0.6, 0.7)
        self.pos_hint = {
            'center_x': 0.5,
            'center_y': 0.5
        }

        self.add_widget(Image(source='Mainboard.jpg'))

        self.greeting = Label(text='Wie ist dein Name?', 
                              font_size=18,
                              color='#33cccc')
                              
        self.add_widget(self.greeting)

        self.user = TextInput(multiline=False,
                              padding_y=(20, 20),
                              size_hint=(1, 0.5))
                              
        self.add_widget(self.user)

        self.entrance_button = Button(text='Eintreten',
                                      size_hint=(1, 0.5),
                                      bold=True,
                                      background_color='#33cccc',
                                      background_normal='')
        self.entrance_button.bind(on_press=self.entrance_button_behaviour)
        self.add_widget(self.entrance_button)    
       


        

    def entrance_button_behaviour(self, *args):
        self.greeting.text = f'Herzlich Willkommen {self.user.text}'
        Clock.schedule_once(self.switch_to_next_view, 2)
        
    def switch_to_next_view(self, *args):
        app.screen_manager.current = 'Tage'
    




class Tage(GridLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.cols = 1
        self.size_hint = (0.6, 0.7)
        self.pos_hint = {
            'center_x': 0.5,
            'center_y': 0.5
        }

        layout = BoxLayout(orientation="vertical")

        layout.add_widget(Label(text="Trainingsplan",font_size=32))

        for day in ["Tag1","Tag2","Tag3"]:
            btn = Button (text=day, font_size=24)
            btn.bind(on_release=self.open_split)
            layout.add_widget(btn)
        self.add_widget(layout)
    
    def open_split(self,instance):
        self.manager.current = instance.text

    def test_tag1(self, *args):
        app.screen_manager.current = 'Tag1'
        
        
class Tag1(GridLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.add_widget(Image(source='Mainboard.jpg'))


class AppNameApp(App):
    def build(self):
        
        self.screen_manager = ScreenManager()
        self.welcome_view = WelcomeView()
        screen = Screen(name='welcomeView')
        screen.add_widget(self.welcome_view)
        self.screen_manager.add_widget(screen)  
        
        
        self.stock_view = Tage()
        screen = Screen(name='Tage')
        screen.add_widget(self.stock_view)
        self.screen_manager.add_widget(screen)
        

        self.view = Tag1()
        screen = Screen(name='Tag1')
        screen.add_widget(self.view)
        self.screen_manager.add_widget(screen)
        
        
        
        return self.screen_manager


    



    

    


if __name__ ==  '__main__':
    app = AppNameApp()
    app.run()