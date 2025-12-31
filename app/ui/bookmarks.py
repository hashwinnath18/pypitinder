from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, Rectangle, RoundedRectangle, Ellipse
from kivy.metrics import dp

from app.storage.db import get_bookmarks

class BookmarksScreen(Screen):
    def on_enter(self):
        self.load_bookmarks()

    def load_bookmarks(self):
        self.clear_widgets()

        root = BoxLayout(orientation="vertical", padding=dp(20), spacing=dp(15))

        # Background
        with root.canvas.before:
            Color(0.05, 0.05, 0.1, 1)
            self.bg_rect = Rectangle()
        root.bind(size=self.update_bg, pos=self.update_bg)

        # Header
        header = BoxLayout(size_hint_y=None, height=dp(80), padding=dp(10))
        title = Label(
            text="📚 My Bookmarks",
            font_size="28sp",
            bold=True,
            color=(0.9, 0.9, 1, 1),
            halign="center"
        )
        header.add_widget(title)

        # Scrollable content
        scroll = ScrollView(size_hint_y=1)
        content = BoxLayout(orientation="vertical", spacing=dp(15), size_hint_y=None, padding=dp(10))
        content.bind(minimum_height=content.setter("height"))

        bookmarks = get_bookmarks()

        if not bookmarks:
            # Empty state
            empty_layout = BoxLayout(orientation="vertical", size_hint_y=None, height=dp(200), spacing=dp(20))
            empty_icon = Label(
                text="📦",
                font_size="48sp",
                color=(0.5, 0.5, 0.6, 1)
            )
            empty_text = Label(
                text="No bookmarks yet!\nSwipe right on packages you like.",
                font_size="18sp",
                color=(0.7, 0.7, 0.8, 1),
                halign="center"
            )
            empty_layout.add_widget(empty_icon)
            empty_layout.add_widget(empty_text)
            content.add_widget(empty_layout)
        else:
            for name, summary in bookmarks:
                # Bookmark card
                bookmark_card = BoxLayout(
                    orientation="horizontal",
                    size_hint_y=None,
                    height=dp(100),
                    padding=dp(15),
                    spacing=dp(15)
                )

                with bookmark_card.canvas.before:
                    Color(0.15, 0.15, 0.2, 1)
                    bookmark_rect = RoundedRectangle(radius=[dp(15)])
                    Color(0.3, 0.3, 0.4, 0.5)
                    bookmark_border = RoundedRectangle(radius=[dp(15)])

                # Store references for updating
                bookmark_card.bookmark_rect = bookmark_rect
                bookmark_card.bookmark_border = bookmark_border

                bookmark_card.bind(pos=self.update_bookmark_card, size=self.update_bookmark_card)

                # Icon
                icon_container = BoxLayout(size_hint=(None, None), size=(dp(50), dp(50)))
                with icon_container.canvas:
                    Color(0.4, 0.6, 0.8, 1)
                    Ellipse(pos=icon_container.pos, size=icon_container.size)
                icon_label = Label(text=name[0].upper(), font_size="20sp", bold=True, color=(1, 1, 1, 1))
                icon_container.add_widget(icon_label)

                # Text content
                text_layout = BoxLayout(orientation="vertical", spacing=dp(5))
                name_label = Label(
                    text=name,
                    font_size="18sp",
                    bold=True,
                    color=(1, 1, 1, 1),
                    size_hint_y=None,
                    height=dp(25),
                    halign="left"
                )
                summary_label = Label(
                    text=summary[:100] + "..." if len(summary) > 100 else summary,
                    font_size="14sp",
                    color=(0.8, 0.8, 0.9, 1),
                    size_hint_y=None,
                    height=dp(40),
                    halign="left",
                    text_size=(self.width - dp(120), None)
                )
                text_layout.add_widget(name_label)
                text_layout.add_widget(summary_label)

                bookmark_card.add_widget(icon_container)
                bookmark_card.add_widget(text_layout)

                content.add_widget(bookmark_card)

        scroll.add_widget(content)

        # Back button
        back_container = BoxLayout(size_hint_y=None, height=dp(70), padding=dp(20))
        back = Button(
            text="⬅ Back to Discovery",
            font_size="18sp",
            bold=True,
            background_color=(0.2, 0.4, 0.6, 1),
            background_normal="",
            size_hint=(1, 1)
        )
        back.bind(on_press=self.go_back)
        back_container.add_widget(back)

        root.add_widget(header)
        root.add_widget(scroll)
        root.add_widget(back_container)

        self.add_widget(root)

    def update_bg(self, instance, *args):
        if hasattr(self, 'bg_rect'):
            self.bg_rect.size = instance.size
            self.bg_rect.pos = instance.pos

    def update_bookmark_card(self, instance, *args):
        if hasattr(instance, 'bookmark_rect') and hasattr(instance, 'bookmark_border'):
            instance.bookmark_rect.pos = instance.pos
            instance.bookmark_rect.size = instance.size
            instance.bookmark_border.pos = (instance.x + 1, instance.y + 1)
            instance.bookmark_border.size = (instance.width - 2, instance.height - 2)

    def go_back(self, instance):
        self.manager.current = "home"
