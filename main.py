from ursina import *
from menu import *
import progress
from ursina.shaders import lit_with_shadows_shader
import json  # Для сохранения прогрессса
from LoadingGame import *
import threading
from LoadingGameStart import *
from tkinter import messagebox

app = Ursina(editor_ui_enabled=False)

permission =  True

# настройка экрана
window.fullscreen = permission
window.title = 'Snake 3D'
mouse.locked = False

# Переменные без значения
colorSnakelist = 0
colorp = 0
sun = 0
player= 0 
up= 0
apple = True
score_text =0
snake=0
food=0
next_direction=0
move_sequence =0

fps = False
fps_text = Text(text='FPS: 0', position=(0.74, 0.47), scale=1, color=color.white)
fps_text.enabled = fps

# Проверяем запускали ли раньше игру
file_path = 'progressdata/data.json'

if os.path.exists(file_path):
    print(f"Файл {file_path} существует.")
    file = True
else:
    print(f"Файл {file_path} не найден.")
    file = False

# Файл с достижениями
if file == True:
    with open(file_path, 'r', encoding='utf-8') as f: 
        dataProfile = int(json.load(f))
        print(dataProfile)
else:
    with open(file_path, 'w', encoding='utf-8') as f:
        dataProfile = 0
        json.dump(dataProfile, f, indent=4, ensure_ascii=False)

def MenuCamera():
    """Камера для меню"""
    camera.position = Vec3(0,0,-20)
    camera.rotation=Vec3(0,0,0)

def CameraGame():
    """Положение камера для меню"""
    camera.rotation_y = 90  
    camera.position =Vec3(-30,30,0)
    camera.rotation_x = 45

# создание карты
def Map():
    """Создает карту"""
    global ob
    ob.append(Entity(model="plane", scale=SIZEMAP, position=(SIZEMAP/2,-1,SIZEMAP/2-1), texture=groundtextur))
    ob.append(Entity(model="cube", scale=SIZEMAP, position=(SIZEMAP/2+0.5,-SIZEMAP/2-1.5,SIZEMAP/2-1), color="#8a8a8a", shader=lit_with_shadows_shader))

# Класс для сегмента змейки  
class SnakeSegment(Entity):
    def __init__(self, position=Vec3(0, 0, 0)):
        super().__init__(
            model='cube',
            color=colorSnake,
            scale=(0.9, 0.9, 0.9),
            position=position,
            texture='white_cube', 
            shader=lit_with_shadows_shader
        )

# Класс для еды  
class Food(Entity):
    def __init__(self):
        super().__init__(
            model='sphere',
            color=color.red,
            scale=0.8,
            texture='white_cube'
        )
        self.respawn()
    
    def respawn(self):
        self.position = Vec3(
            random.randint(0, SIZEMAP-1),
            0,
            random.randint(0, SIZEMAP-1)
        )

def update():
    global direction, next_direction, new_head_pos, fps_text

    fps_text.text = f'FPS: {int(1/time.dt)}' # показывает Fps

    # Обработка управления  
    if held_keys['w'] or held_keys['up arrow']:
        next_direction = Vec3(Speed, 0, 0)
    elif held_keys['s'] or held_keys['down arrow']:
        next_direction = Vec3(-Speed, 0, 0)
    elif held_keys['a'] or held_keys['left arrow']:
        next_direction = Vec3(0, 0, Speed)
    elif held_keys['d'] or held_keys['right arrow']:
        next_direction = Vec3(0, 0, -Speed)

    # Нельзя развернуться на 180 градусов  
    if next_direction != direction * -1:
        direction = next_direction     

def main():
    global score_text, snake, food, next_direction, ob
    # UI элементы  
    score_text = Text(text=f'Яблок: {score}', position=(-0.87, 0.47), scale=1.2, font='шрифт.ttf', color=color.red)
    ob.append(score_text)

    # Надпись старт на 2 секунды
    TextStart = Text(text="Start",scale=10, font="font/шрифт.ttf", position= Vec2(-0.3,0))
    TextBig = 30
    TextPos = Vec2(-0.85,0.3)
    TextStart.animate_scale(TextBig, duration=2)
    TextStart.animate_position(TextPos, duration=2)
    destroy(TextStart, delay=2)

    # Инициализация змейки  
    snake = [SnakeSegment(position=Vec3(0, 0, 0))]
    food = Food()
    ob.append(food)
    next_direction = Vec3(Speed,0,0) 

def move_snake():
    global score, game_over, next_direction, direction, camerastart, new_head_pos, menutextur, move_sequence, dataProfile, apple

    if game_over:
        back()
        move_sequence.pause()
        return

    # Получаем новую позицию головы  
    new_head_pos = snake[0].position + direction

    # Камера   
    camera.position = new_head_pos + Vec3(-30,30,0)

    # Проверка столкновения со стенами  
    if  (new_head_pos.x<0 or new_head_pos.x>SIZEMAP-1 or 
    new_head_pos.z<0 or new_head_pos.z>SIZEMAP-1):
        end_game()
        return
    
    # Проверка столкновения с собой  
    for segment in snake:
        if segment.position == new_head_pos:
            end_game()
            return
        
    # Создаем новую голову  
    new_head = SnakeSegment(position=new_head_pos)
    snake.insert(0, new_head)

    # Проверка съедания еды  
    if distance(new_head_pos, food.position) < 1:
        score += 1  
        apple = True
        score_text.text = f'Яблок: {score}'
        food.respawn()
    else:  
        tail = snake.pop()
        destroy(tail)
    
    # Проверям достижения
    for i in range(5,45,5):
        if score == i:
            if apple:
                t = Text(text=progress.level[i], font="font/шрифт.ttf", scale=5, position=Vec2(-0.2, 0.2))
                Big = 12
                BigPos = Vec2(-0.3, 0.2)
                t.animate_position(BigPos, duration=3)
                t.animate_scale(Big, duration=3)
                destroy(t, delay=3)       
                dataProfile =+5   
                apple = False
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(dataProfile, f, indent=4, ensure_ascii=False)

def end_game():
    global game_over
    game_over = True  

def input(key):
    if key == 'escape':
        if gameState == "game":
            end_game()
        else:
            application.quit() 

def updateMenu():
    global colorp
    player.rotation_x += 1
    player.rotation_z += 1
    player.color = colorp
    time.sleep(0.01)
def nextClick():
    global colorSnake, colorp, ob, up
    if colorp == color.white:
        messagebox.showinfo("Ошибка", "Выберите цвет")
    else:
        colorSnake = colorp   
        for i in ob:
            destroy(i)
        up.pause()
        GameStart()
def clickColor1():
    global colorp, colorSnakelist
    colorp = colorSnakelist[0]
def clickColor2():
    global colorp, colorSnakelist
    colorp = colorSnakelist[1]
def clickColor3():
    global colorp, colorSnakelist
    colorp = colorSnakelist[2]
def clickColor4():
    global colorp, colorSnakelist
    colorp = colorSnakelist[3] 


# Scene
def GameStart():
    global move_sequence
    sun = DirectionalLight(direction=(35, 30, 1), color=color.yellow)
    ob.append(sun)
    Map(); CameraGame(); Sky(); main()
    # Таймер для движения змейки  
    move_sequence = Sequence(
        Func(move_snake),
        Wait(MOVE_SPEED),
        loop=True  
    )
    move_sequence.start() 

def Game():
    global move_sequence, ob, gameState, gameScore, colorSnakelist, colorp, player, up
    gameState = "game"

    # Меню выбора цвета змейки
    ob.append(Entity(model="cube", texture=menutextur, scale=(22, 13), z=10))
    ob.append(Text(text="Выберите цвет", position=(-0.3,0.4), scale=5, font='font/шрифт.ttf'))
    #Цвета змейки
    colorSnakelist = [color.red, color.green, color.violet, color.orange]
    colorp = color.white
    sun = DirectionalLight(direction=(35, 30, 1), color=color.yellow)
    player = Entity(model="cube", scale=(0.9, 0.9, 0.9), position=(0,0, -10), shader=lit_with_shadows_shader)
    ob.append(sun)
    ob.append(player)

    # Кнопки для выбора цвета
    bt1 = Button(text="", color=colorSnakelist[0], scale=(0.1,0.1), position=(1*0.2-0.45,-0.4), collider="box")
    bt2 = Button(text="", color=colorSnakelist[1], scale=(0.1,0.1), position=(2*0.2-0.45,-0.4), collider="box")
    bt3 = Button(text="", color=colorSnakelist[2], scale=(0.1,0.1), position=(3*0.2-0.45,-0.4), collider="box")
    bt4 = Button(text="", color=colorSnakelist[3], scale=(0.1,0.1), position=(4*0.2-0.45,-0.4), collider="box")
    bt1.on_click=clickColor1
    bt2.on_click=clickColor2
    bt3.on_click=clickColor3
    bt4.on_click=clickColor4
    nextb = Button(text="Дальше", color='#6e6e6e', scale=(0.1,0.1), position=(0.8,0), collider="box")
    nextb.on_click = nextClick
    ob.append(nextb)

    for i in range(1,5):
        ob.append(eval(f"bt{i}"))

    up = Sequence(
        Func(updateMenu),
        Wait(0.01),
        loop=True  
    )
    up.start() 

def Menu():
    global ob, gameState
    gameState = "menu"
    # Главное меню с анимациями
    class AnimatedMainMenu(Entity):
        def __init__(self):
            super().__init__()

            self.background = Background() # Загружаем фон      
            ob.append(self.background)

            # Анимированный заголовок
            self.title = Text(
                'Snake 3D',
                position=(0, 0.35),
                scale=5,
                background=True,
                background_color=color.rgba(0, 0, 0, 150),
                origin=(0, 0)
            )
            ob.append(self.title)

            # Эффект свечения заголовка
            self.title_glow = Text('Snake 3D', position=(0.005, 0.345), scale=5.1, color=color.rgba(100, 150, 255, 0.6), origin=(0, 0))          
            ob.append(self.title_glow)

            # Создаем кнопки с анимацией появления
            self.buttons = []
            button_texts = [
                ('Играть', 'start_game'),
                ('Настройки', 'open_settings'),
                ('Рекорды', 'show_scores'),
                ('Выйти', 'quit_game')
            ]

            for i, (text, action) in enumerate(button_texts):
                button = AnimatedButton(
                    text=text,
                    position=(0, 0.05 - i * 0.15),
                    on_click=getattr(self, action)
                )
                self.buttons.append(button)

                # Анимация появления
                button.original_position = button.position
                button.position = (button.position[0], button.position[1] + 1)
                button.animate_position(
                    button.original_position, 
                    duration=0.36, 
                    delay=i * 0.3,
                    curve=curve.out_bounce
                )
        # Запускаем игру
        def start_game(self):
            self.soundButton()
            self.fade_out()
            for i in ob:
                destroy(i)
            # Загрузка игры
            loader = FancyLoader()
            destroy(loader, delay=8)
            timer = threading.Timer(8.0, Game)
            timer.start() # Запускаем таймер

        # Открываем меню
        def open_settings(self):
            self.soundButton()
            self.fade_out()
            for i in ob:
                destroy(i)
            Setting()
        # Открываем достижения
        def show_scores(self):
            self.soundButton()
            self.fade_out()
            for i in ob:
                destroy(i)
            achievements()
        
        # Закрытие на кнопку меню
        def quit_game(self):
            global dataProfile
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(dataProfile, f, indent=4, ensure_ascii=False)
            self.soundButton()
            self.fade_out()
            invoke(application.quit, delay=0.5)

        # Плавное затухание кнопок
        def fade_out(self):
            for button in self.buttons:
                button.animate_position(
                    (button.position[0], button.position[1] - 1),
                    duration=0.3
                )
            self.title.animate_color(color.clear, duration=0.5)
            self.title_glow.animate_color(color.clear, duration=0.5)

        def soundButton(self):
            soundMenu.play()
    AnimatedMainMenu()

# Меню настроек
def Setting():
    global ob, permissionText, TextWindow
    ob.append(Background())
    text = Text(text="Настройки", font="font/шрифт.ttf", scale=6, position=Vec2(-0.3, 0.45))
    ob.append(text)
    bt = Button(
        text='Назад',
        color='#6e6e6e',
        highlight_color=color.cyan,
        collider='box',
        scale=(0.1, 0.1),
        position=(-0.8, -0.4)
    )
    ob.append(bt)
    bt.on_click=back
    ob.append(Text(text="Экран", font="font/шрифт.ttf", scale=2, position=Vec2(-0.5, 0.2)))
    bt =Button(text="Сменить тип экрана", color='#6e6e6e', collider="box", scale=(0.3,0.07), position=(0,0.19))
    bt.on_click=click
    ob.append(bt)

    ob.append(Text(text="Счетчик fps", font="font/шрифт.ttf", scale=2, position=Vec2(-0.5, 0)))
    bt1 =Button(text="Включить/Отключить", color='#6e6e6e', collider="box", scale=(0.3,0.07), position=(0,0))
    ob.append(bt1)
    bt1.on_click=click1

# Обрабатывает нажатие кнопок в меню настроек
def click():
    global permission
    permission = not permission    
    window.fullscreen =  permission
def click1():
    global fps_text, fps
    fps = not fps
    fps_text.enabled = fps  

# Меню достижений 
def achievements():
    global ob, dataProfile
    ob.append(Background())
    text =Text(text="Достижения", font="font/шрифт.ttf", scale=6, position=Vec2(-0.3, 0.45), color=color.red)
    ob.append(text)
    bt = Button(
        text='Назад',
        color='#6e6e6e',
        highlight_color=color.cyan,
        collider='box',
        scale=(0.1, 0.1),
        position=(-0.8, -0.4)
    )
    ob.append(bt)
    bt.on_click=back

    # Достижения
    for i in range(5,45,5):
        # Достижения, которые уже выполнены окрашиваем голубым
        if i <=dataProfile:
            colorprogress = color.blue
        else:
            colorprogress = color.white #Достижения, которые уже выполнены окрашиваем ,белым
        pr = Text(text=i, font="font/шрифт.ttf", color=colorprogress, scale=4, position=Vec2(-0.5, 0.02*(-i) +0.4))
        ob.append(pr)
        name = Text(text=progress.level[i], color=colorprogress, font="font/шрифт.ttf", scale=4, position=Vec2(-0.1, 0.02*(-i) +0.4))
        ob.append(name)

def back():
    for i in ob:
        destroy(i, delay=0.2)
    MenuCamera() # Обновляем камеру
    Menu()  # Переходим в меню

# Загрузка игры
splash = GameSplash()
destroy(splash, delay=2.5)
timer = threading.Timer(2.3, Menu)
timer.start() # Запускаем таймер

app.run()