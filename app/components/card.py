from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, RoundedRectangle
from kivy.animation import Animation

class SwipeCard(BoxLayout):
    def __init__(self, lib, on_left, on_right, **kwargs):
        super().__init__(
            orientation="vertical",
            padding=20,
            spacing=12,
            size_hint=(0.9, 0.85),
            pos_hint={"center_x": 0.5, "center_y": 0.55},
            **kwargs
        )

        self.lib = lib
        self.on_left = on_left
        self.on_right = on_right
        self.start_x = 0

        with self.canvas.before:
            Color(0.12, 0.12, 0.12, 1)
            self.bg = RoundedRectangle(radius=[20])

        self.bind(pos=self.update_bg, size=self.update_bg)

        self.add_widget(Label(
            text=lib["name"],
            font_size="24sp",
            bold=True,
            size_hint_y=None,
            height=40
        ))

        self.add_widget(Label(
            text=lib["summary"],
            font_size="15sp",
            color=(0.8, 0.8, 0.8, 1),
            size_hint_y=None,
            height=30
        ))

        scroll = ScrollView()
        desc = Label(
            text=lib["description"],
            font_size="14sp",
            size_hint_y=None
        )
        desc.bind(texture_size=lambda i, v: setattr(desc, "height", v[1]))
        scroll.add_widget(desc)
        self.add_widget(scroll)

        self.add_widget(Label(
            text="⬅ Skip        Save ➡",
            size_hint_y=None,
            height=30,
            font_size="13sp",
            color=(0.6, 0.6, 0.6, 1)
        ))

    def update_bg(self, *args):
        self.bg.pos = self.pos
        self.bg.size = self.size

    def on_touch_down(self, touch):
        self.start_x = touch.x
        return super().on_touch_down(touch)

    def on_touch_move(self, touch):
        dx = touch.x - self.start_x
        self.x += dx * 0.05
        return super().on_touch_move(touch)

    def on_touch_up(self, touch):
        dx = touch.x - self.start_x

        if dx > 120:
            Animation(x=self.parent.width, duration=0.2).start(self)
            self.on_right(self.lib)
        elif dx < -120:
            Animation(x=-self.width, duration=0.2).start(self)
            self.on_left()
        else:
            Animation(x=self.parent.center_x - self.width / 2, duration=0.2).start(self)

        return super().on_touch_up(touch)
