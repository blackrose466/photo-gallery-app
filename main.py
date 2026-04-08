"""
Simple Photo Gallery App for Android
"""
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.clock import Clock
from kivy.core.window import Window
import os
import threading

Window.size = (360, 640)

class PhotoGalleryApp(App):
    def build(self):
        self.title = "Photo Gallery"
        
        layout = BoxLayout(orientation='vertical', spacing=5)
        
        # Header
        header = BoxLayout(size_hint_y=0.1, padding=10)
        header.add_widget(Label(text="📸 Photo Gallery", font_size=20, bold=True))
        layout.add_widget(header)
        
        # Photo grid
        scroll = ScrollView()
        self.grid = GridLayout(cols=3, spacing=5, size_hint_y=None)
        self.grid.bind(minimum_height=self.grid.setter('height'))
        scroll.add_widget(self.grid)
        layout.add_widget(scroll)
        
        # Status
        self.status = Label(text="Ready", size_hint_y=0.07)
        layout.add_widget(self.status)
        
        return layout

if __name__ == '__main__':
    PhotoGalleryApp().run()
