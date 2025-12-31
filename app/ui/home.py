from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.graphics import Color, Rectangle, RoundedRectangle
from kivy.animation import Animation
from kivy.metrics import dp

from app.services.pypi_service import fetch_random_library
from app.components.card import SwipeCard
from app.storage.db import save_bookmark

class HomeScreen(Screen):
    def on_enter(self):
        self.load_card()

    def load_card(self):
        self.clear_widgets()

        root = BoxLayout(orientation="vertical", spacing=dp(20), padding=dp(20))

        # Beautiful gradient background
        with root.canvas.before:
            # Dark blue gradient background
            Color(0.05, 0.05, 0.1, 1)
            self.bg_rect = Rectangle(size=root.size, pos=root.pos)
            root.bind(size=self.update_bg, pos=self.update_bg)

        # Header with app title
        header = BoxLayout(size_hint_y=None, height=dp(80), padding=dp(20))
        title = Label(
            text="🔍 PyPI Tinder",
            font_size="28sp",
            bold=True,
            color=(0.9, 0.9, 1, 1),
            halign="center"
        )
        header.add_widget(title)

        # Loading indicator (will be replaced by card)
        self.loading_label = Label(
            text="Loading package...",
            font_size="18sp",
            color=(0.7, 0.7, 0.8, 1),
            size_hint_y=0.7
        )

        # Bookmarks button with better styling
        btn_container = BoxLayout(size_hint_y=None, height=dp(70), padding=dp(20))
        btn = Button(
            text="📚 My Bookmarks",
            font_size="18sp",
            bold=True,
            background_color=(0.2, 0.4, 0.6, 1),
            background_normal="",
            size_hint=(1, 1)
        )
        btn.bind(on_press=self.go_to_bookmarks)
        btn_container.add_widget(btn)

        root.add_widget(header)
        root.add_widget(self.loading_label)
        root.add_widget(btn_container)

        self.add_widget(root)

        # Load card asynchronously
        from kivy.clock import Clock
        Clock.schedule_once(lambda dt: self._load_card_async(), 0.1)

    def _load_card_async(self):
        lib = fetch_random_library()

        # Replace loading label with card
        card = SwipeCard(
            lib,
            on_left=self.load_card,
            on_right=self.bookmark_and_next
        )

        # Animate card appearance
        card.opacity = 0
        Animation(opacity=1, duration=0.5).start(card)

        # Replace loading label with card
        self.children[0].remove_widget(self.loading_label)
        self.children[0].add_widget(card, index=1)

    def update_bg(self, *args):
        if hasattr(self, 'bg_rect'):
            self.bg_rect.size = self.children[0].size
            self.bg_rect.pos = self.children[0].pos

    def go_to_bookmarks(self, instance):
        self.manager.current = "bookmarks"

    def bookmark_and_next(self, lib):
        save_bookmark(lib)
        # Show brief success message
        self.show_bookmark_feedback()
        from kivy.clock import Clock
        Clock.schedule_once(lambda dt: self.load_card(), 1.5)

    def show_bookmark_feedback(self):
        feedback = Label(
            text="✅ Bookmarked!",
            font_size="20sp",
            bold=True,
            color=(0.3, 0.8, 0.3, 1),
            size_hint=(1, 0.7),
            pos_hint={"center_x": 0.5, "center_y": 0.5}
        )
        self.add_widget(feedback)
        Animation(opacity=0, duration=1.5).start(feedback)
