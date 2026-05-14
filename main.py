import kivy 
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button 
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout

media_list = [
    {"song": "Blinding Lights", "artist": "The Weeknd"},
    {"song": "Shape of You", "artist": "Ed Sheeran"},
    {"song": "Levitating", "artist": "Dua Lipa"},
    {"song": "Believer", "artist": "Imagine Dragons"},
    {"song": "Perfect", "artist": "Ed Sheeran"},
    {"song": "Closer", "artist": "Chainsmokers"},
    {"song": "Hymn for the Weekend", "artist": "Coldplay"}
]
class MediaApp(App):
    def build(self):
        main_layout = BoxLayout(
            orientation='vertical',
            padding=15,
            spacing=10
        )
        title = Label(
            text="Media Browser",
            font_size=30,
            size_hint=(1, 0.15)
        )
        main_layout.add_widget(title)
        scroll = ScrollView()
        grid = GridLayout(
            cols=1,
            spacing=10,
            size_hint_y=None
        )
        grid.bind(minimum_height=grid.setter('height'))
        for media in media_list:
            btn = kivy.uix.button.Button(
                text=f"{media['song']} - {media['artist']}",
                size_hint_y=None,
                height=60,
                font_size=20
            )
            btn.bind(on_press=lambda x, m=media: self.show_details(m))
            grid.add_widget(btn)
        scroll.add_widget(grid)
        main_layout.add_widget(scroll)
        return main_layout
    def show_details(self, media):
        content = BoxLayout(
            orientation='vertical',
            padding=20,
            spacing=20
        )
        details = Label(
            text=f"Song: {media['song']}\nArtist: {media['artist']}",
            font_size=22
        )
        close_btn = kivy.uix.button.Button(
            text="Close",
            size_hint=(1, 0.3)
        )
        content.add_widget(details)
        content.add_widget(close_btn)
        popup = Popup(
            title="Media Details",
            content=content,
            size_hint=(0.8, 0.5)
        )
        close_btn.bind(on_press=popup.dismiss)
        popup.open()
if __name__ == "__main__":
    MediaApp().run()