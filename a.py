# def restart_game():
#     global snake, direction, next_direction, score, game_over, GameState
  
#     # Удаляем старую змейку  
#     for segment in snake:
#         destroy(segment)
  
#     # Сбрасываем переменные  
#     snake = [SnakeSegment(position=Vec3(0, 0, 0))]
#     direction = Vec3(1, 0, 0)
#     next_direction = Vec3(1, 0, 0)
#     score = 0  
#     game_over = False
  
#     # Обновляем UI  
#     score_text.text = f'Яблок: {score}'
  
#     # Перемещаем еду  
#     food.respawn()