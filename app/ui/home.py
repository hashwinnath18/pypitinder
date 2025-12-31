from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle

from app.services.pypi_service import fetch_random_library
from app.components.card import SwipeCard
from app.storage.db import save_bookmark

class HomeScreen(Screen):
    def on_enter(self):
        self.load_card()

    def load_card(self):
        self.clear_widgets()

        root = BoxLayout(orientation="vertical", spacing=10)

        with root.canvas.before:
            Color(0.05, 0.05, 0.05, 1)
            bg = Rectangle(size=root.size, pos=root.pos)
            root.bind(size=lambda *_: setattr(bg, "size", root.size))
            root.bind(pos=lambda *_: setattr(bg, "pos", root.pos))

        lib = fetch_random_library()

        card = SwipeCard(
            lib,
            on_left=self.load_card,
            on_right=self.bookmark_and_next
        )

        btn = Button(
            text="📚 Bookmarks",
            size_hint_y=None,
            height=55
        )
        btn.bind(on_press=lambda x: setattr(self.manager, "current", "bookmarks"))

        root.add_widget(card)
        root.add_widget(btn)

        self.add_widget(root)

    def bookmark_and_next(self, lib):
        save_bookmark(lib)
        self.load_card()
