from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window

Window.clearcolor = (0.1, 0.1, 0.2, 1)

class UsmanApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=30, spacing=15)
        self.my_label = Label(text="Usman Age Checker", font_size=26, color=(1, 1, 0, 1))
        self.name_input = TextInput(hint_text="Type your name", size_hint_y=None, height=55, font_size=20)
        self.age_input = TextInput(hint_text="Type your age", input_filter='int', size_hint_y=None, height=55, font_size=20)
        my_button = Button(text="Check Me!", size_hint_y=None, height=60, font_size=22, background_color=(0, 0.8, 0, 1))
        my_button.bind(on_press=self.check)
        layout.add_widget(self.my_label)
        layout.add_widget(self.name_input)
        layout.add_widget(self.age_input)
        layout.add_widget(my_button)
        return layout

    def check(self, instance):
        name = self.name_input.text
        age_text = self.age_input.text
        if age_text == "":
            self.my_label.text = "Type your age first!"
        else:
            age = int(age_text)
            if age >= 18:
                self.my_label.text = f"Hello {name}!\nYou be ADULT!"
            else:
                self.my_label.text = f"Hello {name}!\nYou still be pikin!"

UsmanApp().run()
