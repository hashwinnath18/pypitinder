from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView

from app.storage.db import get_bookmarks

class BookmarksScreen(Screen):
    def on_enter(self):
        self.clear_widgets()

        root = BoxLayout(orientation="vertical", padding=10)

        scroll = ScrollView()
        content = BoxLayout(orientation="vertical", spacing=10, size_hint_y=None)
        content.bind(minimum_height=content.setter("height"))

        for name, summary in get_bookmarks():
            content.add_widget(Label(
                text=f"[b]{name}[/b]\n{summary}",
                markup=True,
                size_hint_y=None,
                height=80
            ))

        scroll.add_widget(content)

        back = Button(text="⬅ Back", size_hint_y=None, height=50)
        back.bind(on_press=lambda x: setattr(self.manager, "current", "home"))

        root.add_widget(scroll)
        root.add_widget(back)
        self.add_widget(root)
