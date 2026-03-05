from ursina import *

# Загрузка игры
class FancyLoader(Entity):
    def __init__(self):
        super().__init__(parent=camera.ui)
        
        # Фон с размытием  
        self.background = Entity(
            parent=self,
            model='quad',
            scale=(2, 2),
            color="#1c8200",
            z=1  
        )
        
        # Вращающиеся кольца  
        self.rings = []
        ring_colors = [color.cyan, color.violet, color.orange]
        
        for i in range(3):
            ring = Entity(
                parent=self,
                model=Circle(resolution=50, mode='line'),
                scale=0.2 + i * 0.1,
                color=ring_colors[i],
                thickness=2 - i * 0.5  
            )
            self.rings.append(ring)
        
        # Центральный элемент  
        self.center = Entity(
            parent=self,
            model='sphere',
            scale=0.05,
            color=color.white,
            texture='white_cube'
        )
        
        # Процент загрузки  
        self.percentage = Text(
            parent=self,
            text='0%',
            position=(-0.05, -0.3, 0),
            scale=3,
            color=color.white  
        )
        
        # Подпись  
        self.label = Text(
            parent=self,
            text='Инициализация системы',
            position=(-0.15, -0.4, 0),
            scale=1.2,
            color=color.light_gray  
        )
        
        self.progress = 0  
        self.rotation_speeds = [50, -30, 20]
        
    def update(self):
        global game
        # Вращение колец  
        for i, ring in enumerate(self.rings):
            ring.rotation_z += self.rotation_speeds[i] * time.dt
        
        # Пульсация центра  
        self.center.scale = 0.05 + sin(time.time() * 3) * 0.01
        
        # Обновление прогресса  
        if self.progress < 100:
            self.progress += 15 * time.dt  
            self.percentage.text = f'{int(self.progress)}%'
            
            # Меняем текст в зависимости от прогресса  
            if self.progress < 30:
                self.label.text = 'Загрузка текстур...'
            elif self.progress < 60:
                self.label.text = 'Инициализация модулей...'
            elif self.progress < 90:
                self.label.text = 'Финальная настройка...'
            else:
                self.label.text = 'Готово!'