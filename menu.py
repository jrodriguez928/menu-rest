import kivy
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivy.graphics import Color, Rectangle
import json

kivy.require('2.0.0')

class MenuScreen(Screen):
    def __init__(self, **kwargs):
        super(MenuScreen, self).__init__(**kwargs)
        self.layout = BoxLayout(orientation='vertical')

        with self.canvas.before:
            Color(0.2, 0.5, 0.2, 1)
            self.rect = Rectangle(size=self.size, pos=self.pos)

        self.title = Label(text="Menú de Lynguini", font_size=40, size_hint=(1, 0.2), color=(1, 1, 1, 1))
        self.layout.add_widget(self.title)

        self.menu_button = Button(text="Ver Menú", font_size=24, background_normal='', background_color=(0.3, 0.6, 0.3, 1),
                                  size_hint=(1, 0.8))
        self.menu_button.bind(on_press=self.show_categories)
        self.layout.add_widget(self.menu_button)

        self.add_widget(self.layout)

    def show_categories(self, instance):
        self.manager.current = 'categories'

class CategoriesScreen(Screen):
    def __init__(self, **kwargs):
        super(CategoriesScreen, self).__init__(**kwargs)
        self.layout = BoxLayout(orientation='vertical', padding=10)

        with self.canvas.before:
            Color(0.2, 0.5, 0.2, 1)
            self.rect = Rectangle(size=self.size, pos=self.pos)

        self.title = Label(text="Categorías", font_size=36, size_hint=(1, 0.1), color=(1, 1, 1, 1))
        self.layout.add_widget(self.title)

        try:
            with open('articulos.json', 'r') as file:
                data = json.load(file)
        except FileNotFoundError:
            print("No se encontró el archivo de menú")
            return
        except json.JSONDecodeError:
            print("Error al leer el archivo JSON")
            return
        
        for category in data['categorias']:
            button = Button(
                text=category['nombre'],
                font_size=24,
                background_normal='',
                background_color=(0.3, 0.6, 0.3, 1),
                size_hint=(1, None),
                height=60
            )
            button.bind(on_press=lambda instance, category=category: self.show_products(category))
            self.layout.add_widget(button)

        self.add_widget(self.layout)

    def show_products(self, category):
        self.manager.current = 'products'
        self.manager.get_screen('products').load_products(category)

class ProductsScreen(Screen):
    def __init__(self, **kwargs):
        super(ProductsScreen, self).__init__(**kwargs)
        self.layout = BoxLayout(orientation='vertical', padding=10)

    def load_products(self, category):
        self.layout.clear_widgets()
        self.title = Label(text=f"Productos - {category['nombre']}", font_size=32, size_hint=(1, 0.1))
        self.layout.add_widget(self.title)

        grid = GridLayout(cols=2, size_hint_y=None)
        grid.bind(minimum_height=grid.setter('height'))

        for product in category['productos']:
            name_label = Label(text=product['nombre'], size_hint_y=None, height=40)
            price_label = Label(text=f"${product['precio']}", size_hint_y=None, height=40)
            grid.add_widget(name_label)
            grid.add_widget(price_label)

        scroll = ScrollView(size_hint=(1, None), height=500)
        scroll.add_widget(grid)
        self.layout.add_widget(scroll)

        back_button = Button(text="Volver", size_hint=(1, 0.1))
        back_button.bind(on_press=self.back_to_categories)
        self.layout.add_widget(back_button)

        self.add_widget(self.layout)

    def back_to_categories(self, instance):
        self.manager.current = 'categories'

class RestaurantApp(App):
    def build(self):
        screen_manager = ScreenManager(transition=FadeTransition(duration=0.5))

        screen_manager.add_widget(MenuScreen(name='menu'))
        screen_manager.add_widget(CategoriesScreen(name='categories'))
        screen_manager.add_widget(ProductsScreen(name='products'))

        return screen_manager
    
if __name__ == '__main__':
    RestaurantApp().run()
