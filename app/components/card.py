from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.image import Image
from kivy.graphics import Color, RoundedRectangle, Rectangle, Ellipse
from kivy.animation import Animation
from kivy.metrics import dp

class SwipeCard(BoxLayout):
    def __init__(self, lib, on_left, on_right, **kwargs):
        super().__init__(
            orientation="vertical",
            padding=dp(25),
            spacing=dp(15),
            size_hint=(0.9, 0.85),
            pos_hint={"center_x": 0.5, "center_y": 0.55},
            **kwargs
        )

        self.lib = lib
        self.on_left = on_left
        self.on_right = on_right
        self.start_x = 0

        # Enhanced background with gradient effect
        with self.canvas.before:
            # Main card background
            Color(0.15, 0.15, 0.2, 1)
            self.bg = RoundedRectangle(radius=[dp(25)])
            # Subtle border
            Color(0.3, 0.3, 0.4, 0.8)
            self.border = RoundedRectangle(radius=[dp(25)], size=(self.width-2, self.height-2), pos=(self.x+1, self.y+1))

        self.bind(pos=self.update_bg, size=self.update_bg)

        # Header section with package name and icon placeholder
        header = BoxLayout(orientation="horizontal", size_hint_y=None, height=dp(60), spacing=dp(15))

        # Package icon placeholder (circle)
        icon_container = BoxLayout(size_hint=(None, None), size=(dp(50), dp(50)), padding=dp(5))
        with icon_container.canvas:
            Color(0.4, 0.6, 0.8, 1)
            Ellipse(pos=icon_container.pos, size=icon_container.size)
        icon_label = Label(
            text=lib["name"][0].upper(),
            font_size="20sp",
            bold=True,
            color=(1, 1, 1, 1),
            halign="center",
            valign="middle"
        )
        icon_container.add_widget(icon_label)

        title_layout = BoxLayout(orientation="vertical", spacing=dp(5), size_hint_x=1)
        title_layout.add_widget(Label(
            text=lib["name"],
            font_size="26sp",
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(35),
            halign="left",
            text_size=(None, dp(35))
        ))
        title_layout.add_widget(Label(
            text=lib.get("version", "Latest"),
            font_size="14sp",
            color=(0.7, 0.8, 0.9, 1),
            size_hint_y=None,
            height=dp(25),
            halign="left"
        ))

        header.add_widget(icon_container)
        header.add_widget(title_layout)
        self.add_widget(header)

        # Summary with better styling
        summary_bg = BoxLayout(size_hint_y=None, height=dp(60), padding=dp(15))
        with summary_bg.canvas.before:
            Color(0.2, 0.2, 0.25, 1)
            self.summary_rect = RoundedRectangle(radius=[dp(10)])
        summary_bg.bind(pos=self.update_summary_bg, size=self.update_summary_bg)

        summary_label = Label(
            text=lib["summary"],
            font_size="16sp",
            color=(0.9, 0.9, 0.95, 1),
            halign="left",
            valign="top",
            size_hint=(1, 1),
            text_size=(None, None)
        )
        self.summary_label = summary_label

        # Description in scrollable area
        scroll = ScrollView(size_hint_y=1, do_scroll_x=False)
        desc_container = BoxLayout(orientation="vertical", size_hint_y=None, padding=dp(15), spacing=dp(10))
        desc_container.bind(minimum_height=desc_container.setter("height"))

        desc_title = Label(
            text="Description",
            font_size="18sp",
            bold=True,
            color=(0.8, 0.9, 1, 1),
            size_hint_y=None,
            height=dp(30),
            halign="left"
        )
        desc_container.add_widget(desc_title)

        desc = Label(
            text=lib["description"],
            font_size="14sp",
            color=(0.85, 0.85, 0.9, 1),
            size_hint_y=None,
            halign="left",
            text_size=(None, None)
        )
        desc.bind(texture_size=lambda i, v: setattr(desc, "height", v[1] + dp(10)))
        self.desc = desc
        desc_container.add_widget(desc)

        # Additional info if available
        if lib.get("author"):
            author_info = Label(
                text=f"Author: {lib['author']}",
                font_size="13sp",
                color=(0.7, 0.8, 0.9, 1),
                size_hint_y=None,
                height=dp(25),
                halign="left"
            )
            desc_container.add_widget(author_info)

        if lib.get("license"):
            license_info = Label(
                text=f"License: {lib['license']}",
                font_size="13sp",
                color=(0.7, 0.8, 0.9, 1),
                size_hint_y=None,
                height=dp(25),
                halign="left"
            )
            desc_container.add_widget(license_info)

        scroll.add_widget(desc_container)
        self.add_widget(scroll)

        # Action buttons with better styling
        actions = BoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=dp(60),
            spacing=dp(20),
            padding=dp(10)
        )

        skip_btn = BoxLayout(size_hint=(0.4, 1))
        with skip_btn.canvas.before:
            Color(0.8, 0.3, 0.3, 0.8)
            self.skip_rect = RoundedRectangle(radius=[dp(15)])
        skip_btn.bind(pos=self.update_skip_btn, size=self.update_skip_btn)

        skip_label = Label(
            text="❌ Skip",
            font_size="16sp",
            bold=True,
            color=(1, 1, 1, 1),
            halign="center",
            valign="middle"
        )
        skip_btn.add_widget(skip_label)

        save_btn = BoxLayout(size_hint=(0.4, 1))
        with save_btn.canvas.before:
            Color(0.3, 0.8, 0.3, 0.8)
            self.save_rect = RoundedRectangle(radius=[dp(15)])
        save_btn.bind(pos=self.update_save_btn, size=self.update_save_btn)

        save_label = Label(
            text="💾 Save",
            font_size="16sp",
            bold=True,
            color=(1, 1, 1, 1),
            halign="center",
            valign="middle"
        )
        save_btn.add_widget(save_label)

        actions.add_widget(BoxLayout())  # Spacer
        actions.add_widget(skip_btn)
        actions.add_widget(save_btn)
        actions.add_widget(BoxLayout())  # Spacer

        self.add_widget(actions)

    def update_bg(self, *args):
        self.bg.pos = self.pos
        self.bg.size = self.size
        if hasattr(self, 'border'):
            self.border.pos = (self.x + 1, self.y + 1)
            self.border.size = (self.width - 2, self.height - 2)

        # Update text sizes for proper wrapping
        if hasattr(self, 'summary_label'):
            self.summary_label.text_size = (self.width - dp(60), None)
        if hasattr(self, 'desc'):
            self.desc.text_size = (self.width - dp(60), None)

    def update_summary_bg(self, instance, *args):
        if hasattr(self, 'summary_rect'):
            self.summary_rect.pos = instance.pos
            self.summary_rect.size = instance.size

    def update_skip_btn(self, instance, *args):
        if hasattr(self, 'skip_rect'):
            self.skip_rect.pos = instance.pos
            self.skip_rect.size = instance.size

    def update_save_btn(self, instance, *args):
        if hasattr(self, 'save_rect'):
            self.save_rect.pos = instance.pos
            self.save_rect.size = instance.size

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
            Animation(x=self.parent.width, duration=0.3).start(self)
            self.on_right(self.lib)
        elif dx < -120:
            Animation(x=-self.width, duration=0.3).start(self)
            self.on_left()
        else:
            Animation(x=self.parent.center_x - self.width / 2, duration=0.3).start(self)

        return super().on_touch_up(touch)
