# Файл для переменных
from ursina import *
from ursina import Audio

# Переменные игры
SIZEMAP =  40
MOVE_SPEED = 0.05
Speed = 1/2
score = 0  
game_over = False
colorSnake = color.violet
direction = Vec3(0,0,0)

gameState = "menu"

ob =[]

# импорт музыки
backgroundmusic = Audio('sound/GameBackground.mp3', loop=True, autoplay=False, volume=0.3)
soundMenu = Audio('menu.mp3', loop=False, autoplay=False)

# Загружаем текстуры 
groundtextur = load_texture('asset/ground.jpg')
menutextur = load_texture('asset/menu.jpg')