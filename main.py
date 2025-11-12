import pygame as pg
import random as rd
from entity import entity
from shape_entity import shape_entity
# Initialize Pygame
pg.init()

# Set up the game window
screen = pg.display.set_mode((800, 600))
pg.display.set_caption("Halloween Shooter")
icon = pg.image.load("assets/enemy.png")
pg.display.set_icon(icon)

score = 0
font = pg.font.Font('assets/fonts/HomeVideoBold-R90Dv.ttf', 32)

# Player 
player: entity = entity("player.png", screen, 370, 479)

# Enemy
enemy: entity = entity("enemy.png", screen, rd.randint(0, 736), rd.randint(50, 150))
enemy.velocity['x'] = 0.3
enemy.velocity['y'] = 40

# Bullets
bullets: list[entity|shape_entity] = []
 
# Screen elements
def show_score(x, y) -> None:
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (x, y))
   
# Game loop
running = True
while running:
   
    screen.fill((255, 100, 50))

    for event in pg.event.get():
    # Check If Game Window Is Closed
        if event.type == pg.QUIT:
            running = False
        
        # Check if mouse has been pressed # this code is for the future
        # if event.type == pg.MOUSEBUTTONDOWN:
        #    mouse_x, mouse_y = event.pos
        #    button_pressed = event.button
        #    print(f"Mouse Clicked at ({mouse_x}, {mouse_y})")
        #    print(f"Button pressed: {button_pressed}")

        # Check What KeyBoard Key Is Beening Pressed
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_x:
                player_width = player.image.get_width()
                new_bullet = entity("bullet.png", screen, player.pos['x'] + 16, player.pos['y'])
                new_bullet.velocity['y'] = 0.5
                bullets.append(new_bullet)
            elif event.key == pg.K_z:
                laser = shape_entity (
                    screen,
                    x = player.pos['x'] + 30,
                    y = player.pos['y'],
                    color = (255, 0, 0),
                    width = 4,
                    height = 20
                )
                laser.velocity['y'] = 0.8
                bullets.append(laser)

    # Code Will Run During Game {
    
    # Gets list of all keys currently pressed
    keys = pg.key.get_pressed()
    player.velocity['x'] = 0.0

    if keys[pg.K_LEFT]:
        player.velocity['x'] -= 0.3
    if keys[pg.K_RIGHT]:
        player.velocity['x'] += 0.3

    # player movement
    player.pos['x'] += player.velocity['x']
    
    if player.pos['x'] < -64:
        player.pos['x'] = 800
    if player.pos['x'] > 800:
        player.pos['x'] = -64
    
    # enemy movement
    enemy.pos['x'] += enemy.velocity['x']
    
    if enemy.pos['x'] <= 0:
        enemy.velocity['x'] = 0.3
        enemy.pos['y'] += enemy.velocity['y']
    if enemy.pos['x'] >= 736:
        enemy.velocity['x'] = -0.3
        enemy.pos['y'] += enemy.velocity['y']
    
    # bulllet managment
    for b in bullets[:]:
        # Move and draw the bullet
        b.pos['y'] -= b.velocity['y']
        b.entity_make()

        # Check for collision with the enemy
        if enemy.is_collision(b):
            score += 1
            enemy.respawn(rd.randint(0, 736), rd.randint(50, 150))
            bullets.remove(b) # Remove this bullet
            continue          # Skip to the next bullet

        # Check if bullet went off-screen
        if b.pos['y'] < 0:
            bullets.remove(b) # Remove this bullet

    player.entity_make()
    enemy.entity_make()

    show_score(10, 10)

    pg.display.update()
    # } END

# Quit pygame
pg.quit()
