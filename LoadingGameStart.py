from ursina import *

# Создаем UI для заставки  
class GameSplash(Entity):
    def __init__(self):
        super().__init__(parent=camera.ui)
        
        # Фон  
        self.background = Entity(
            parent=self,
            model='quad',
            color="#1c8200",
            scale=(2, 1),
            z=0.1  
        )
        
        # Название игры  
        self.title = Text(
            parent=self,
            text='Snake 3D',
            origin=(0, 0),
            scale=3,
            y=0.1,
            color=color.gold  
        )
        
        # Подзаголовок  
        self.subtitle = Text(
            parent=self,
            text='Loading...',
            origin=(0, 0),
            scale=1.5,
            y=-0.1,
            color=color.light_gray  
        )
        
        # Индикатор загрузки  
        self.loading_bar = Entity(
            parent=self,
            model='quad',
            color=color.cyan,
            scale=(0, 0.02),
            y=-0.2  
        )
        
        # Запускаем анимации  
        self.start_animations()
    
    def start_animations(self):
        # Анимация появления текста  
        self.title.animate_scale((4, 4, 1), duration=1, curve=curve.out_back)
        
        # Анимация индикатора загрузки  
        self.loading_bar.animate_scale_x(1.5, duration=2, curve=curve.linear)
        
        # Меняем текст после загрузки  
        invoke(self.change_text, delay=1.5)
        
        # Исчезаем через 3 секунды  
        invoke(self.fade_out, delay=3)
    
    def change_text(self):
        self.subtitle.text = 'Ready!'
        self.subtitle.color = color.green
    
    def fade_out(self):
        # Плавное исчезновение всей заставки  
        self.animate_color(color.clear, duration=1, curve=curve.linear)
        invoke(destroy, self, delay=1.1)