from kivy.app import App
from kivy.uix.screenmanager import ScreenManager

from app.ui.home import HomeScreen
from app.ui.bookmarks import BookmarksScreen
from app.storage.db import init_db

class PyPiSwipeApp(App):
    def build(self):
        init_db()

        sm = ScreenManager()
        sm.add_widget(HomeScreen(name="home"))
        sm.add_widget(BookmarksScreen(name="bookmarks"))
        return sm

if __name__ == "__main__":
    PyPiSwipeApp().run()
