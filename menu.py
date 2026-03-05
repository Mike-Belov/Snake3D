from ursina import *
from data import *

# Фон
class Background(Entity):
    def __init__(self):
        super().__init__(
            model='cube',
            texture=menutextur,
            scale=(22, 13),
            z=10
        )

# Анимированная кнопка
class AnimatedButton(Button):
    def __init__(self, text='', **kwargs):
        super().__init__(
            color='#6e6e6e',
            text=text,
            scale=(0.35, 0.12),
            **kwargs
        )

        self.colorText = '#6e6e6e'
        
        self.original_scale = self.scale 
        self.hover_scale = (self.scale_x * 1.3, self.scale_y * 1.3)

        self.text_entity.scale = 8
        self.text_entity.position = (0.0, -0.025)
        self.text_entity.font = 'font/шрифт.ttf'
        
    def on_mouse_enter(self):
        self.animate_scale(self.hover_scale, duration=0.05)
        
    def on_mouse_exit(self):
        self.animate_scale(self.original_scale, duration=0.05)
        
    def on_click(self):
        self.animate_scale((self.scale_x * 0.9, self.scale_y * 0.9), duration=0.05)
        self.animate_color(self.pressed_color, duration=0.05)
        invoke(setattr, self, 'scale', self.original_scale, delay=0.05)