
import pygame
import sys
import random
import math

pygame.init()

W, H = 900, 500
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("PIXEL QUEST")
clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 23, bold=True)
bigfont = pygame.font.SysFont("Arial", 55, bold=True)

# PALETA DE CORES
WHITE = (255, 255, 255)
BLACK = (35, 35, 55)
BLUE = (75, 160, 255)
GREEN = (75, 200, 110)
GOLD = (255, 210, 55)
RED = (245, 80, 100)
PURPLE = (150, 100, 230)
PINK = (255, 130, 180)
SKY = (120, 195, 255)

world_width = 3200
camera = 0
score = 0
lives = 3
game_state = "menu"

player = pygame.Rect(80, 300, 35, 48)
velocity_y = 0
speed = 5
on_ground = False

platforms = [
    pygame.Rect(0,450,700,50),
    pygame.Rect(780,450,600,50),
    pygame.Rect(1480,450,650,50),
    pygame.Rect(2250,450,950,50),
    pygame.Rect(250,350,150,20),
    pygame.Rect(500,280,150,20),
    pygame.Rect(900,350,180,20),
    pygame.Rect(1200,300,150,20),
    pygame.Rect(1650,350,180,20),
    pygame.Rect(1950,280,160,20),
    pygame.Rect(2450,350,180,20),
    pygame.Rect(2750,290,180,20)
]

coins = [
    pygame.Rect(x,y,20,20)
    for x,y in [
        (280,310),(530,240),(850,400),
        (950,310),(1240,260),(1700,310),
        (2000,240),(2500,310),(2800,250)
    ]
]

enemies = [
    {"rect":pygame.Rect(550,410,35,40),"direction":1},
    {"rect":pygame.Rect(1100,410,35,40),"direction":-1},
    {"rect":pygame.Rect(1800,410,35,40),"direction":1},
    {"rect":pygame.Rect(2600,410,35,40),"direction":-1}
]

left_button = pygame.Rect(30,390,75,75)
right_button = pygame.Rect(120,390,75,75)
jump_button = pygame.Rect(790,385,85,85)

def draw_text(text,x,y,color=WHITE,font_used=font):
    image = font_used.render(text,True,color)
    screen.blit(image,(x,y))

def reset_game():
    global velocity_y, score, lives, camera
    player.x = 80
    player.y = 300
    velocity_y = 0
    score = 0
    lives = 3
    camera = 0
    coins.clear()
    coins.extend([
        pygame.Rect(x,y,20,20)
        for x,y in [
            (280,310),(530,240),(850,400),
            (950,310),(1240,260),(1700,310),
            (2000,240),(2500,310),(2800,250)
        ]
    ])

def draw_button(rect,label):
    pygame.draw.rect(screen,PURPLE,rect,border_radius=22)
    pygame.draw.rect(screen,WHITE,rect,3,border_radius=22)
    draw_text(label,rect.centerx-13,rect.centery-19)

# =================================
# CENARIO PIXEL QUEST
# =================================

def draw_background():
    screen.fill((115, 195, 255))

    # Sol
    pygame.draw.circle(screen, (255, 225, 100), (760, 85), 45)

    # Nuvens
    for x in range(-100, W + 200, 220):
        pygame.draw.circle(screen, WHITE, (x, 90), 24)
        pygame.draw.circle(screen, WHITE, (x+25, 80), 30)
        pygame.draw.circle(screen, WHITE, (x+55, 95), 23)

    # Montanhas
    for x in range(-200, W+300, 250):
        pygame.draw.polygon(screen, (110, 145, 205), [
            (x, 350), (x+120, 150), (x+250, 350)
        ])

    # Colinas
    pygame.draw.ellipse(screen, (90, 195, 115),
                        (-100, 280, 600, 300))
    pygame.draw.ellipse(screen, (75, 180, 105),
                        (300, 300, 700, 250))


def draw_player(x, y):
    t = pygame.time.get_ticks() / 150

    # Sombra
    pygame.draw.ellipse(screen, (50, 100, 80),
                        (x+3, y+43, 34, 9))

    # Corpo
    pygame.draw.rect(screen, BLUE,
                     (x+5, y+17, 27, 28),
                     border_radius=10)

    # Cabeça
    pygame.draw.circle(screen, (255, 205, 160),
                       (x+18, y+13), 16)

    # Cabelo
    pygame.draw.arc(screen, BLACK,
                    (x+2, y-3, 32, 25),
                    math.pi, 2*math.pi, 6)

    # Olhos
    pygame.draw.circle(screen, BLACK, (x+12, y+13), 2)
    pygame.draw.circle(screen, BLACK, (x+23, y+13), 2)

    # Sorriso
    pygame.draw.arc(screen, RED,
                    (x+12, y+15, 13, 9),
                    0, math.pi, 2)

    # Pernas animadas
    leg = int(math.sin(t) * 4)
    pygame.draw.rect(screen, PURPLE,
                     (x+8, y+40, 8, 9+leg),
                     border_radius=4)
    pygame.draw.rect(screen, PURPLE,
                     (x+21, y+40, 8, 9-leg),
                     border_radius=4)


def draw_enemy(rect):
    t = pygame.time.get_ticks() / 180
    bounce = int(math.sin(t) * 3)

    x = rect.x - camera
    y = rect.y + bounce

    # Corpo de monstrinho
    pygame.draw.ellipse(screen, (245, 105, 130),
                        (x, y, 36, 38))

    # Olhos
    pygame.draw.circle(screen, WHITE, (x+10, y+13), 7)
    pygame.draw.circle(screen, WHITE, (x+26, y+13), 7)

    pygame.draw.circle(screen, BLACK, (x+11, y+13), 3)
    pygame.draw.circle(screen, BLACK, (x+25, y+13), 3)

    # Boca
    pygame.draw.arc(screen, BLACK,
                    (x+10, y+18, 17, 12),
                    0, math.pi, 2)


def draw_coin(rect):
    pulse = abs(math.sin(pygame.time.get_ticks()/180))
    radius = 9 + int(pulse*3)

    x = rect.centerx - camera
    y = rect.centery

    pygame.draw.circle(screen, (220, 145, 20),
                       (x, y), radius+3)
    pygame.draw.circle(screen, GOLD,
                       (x, y), radius)
    pygame.draw.circle(screen, WHITE,
                       (x-3, y-4), 3)

# =================================
# CONTROLES E LOGICA DO JOGO
# =================================

running = True
touch_left = False
touch_right = False

while running:
    clock.tick(60)

    jump_pressed = False
    move_left = False
    move_right = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key in (pygame.K_SPACE, pygame.K_UP):
                jump_pressed = True
            elif event.key == pygame.K_RETURN:
                if game_state != "playing":
                    reset_game()
                    game_state = "playing"

        elif event.type in (pygame.MOUSEBUTTONDOWN, pygame.FINGERDOWN):
            if event.type == pygame.FINGERDOWN:
                mx = int(event.x * W)
                my = int(event.y * H)
            else:
                mx, my = event.pos

            if game_state != "playing":
                reset_game()
                game_state = "playing"
            else:
                if left_button.collidepoint(mx, my):
                    touch_left = True
                if right_button.collidepoint(mx, my):
                    touch_right = True
                if jump_button.collidepoint(mx, my):
                    jump_pressed = True

        elif event.type in (pygame.MOUSEBUTTONUP, pygame.FINGERUP):
            touch_left = False
            touch_right = False

    keys = pygame.key.get_pressed()
    mouse_buttons = pygame.mouse.get_pressed()
    mx, my = pygame.mouse.get_pos()

    move_left = bool(
        keys[pygame.K_LEFT] or keys[pygame.K_a]
        or (mouse_buttons[0] and left_button.collidepoint(mx, my))
        or touch_left
    )
    move_right = bool(
        keys[pygame.K_RIGHT] or keys[pygame.K_d]
        or (mouse_buttons[0] and right_button.collidepoint(mx, my))
        or touch_right
    )

    if game_state == "playing":
        draw_background()

        if move_left:
            player.x -= speed

        if move_right:
            player.x += speed

        if jump_pressed and on_ground:
            velocity_y = -13
            on_ground = False

        velocity_y = min(velocity_y + 0.6, 15)
        player.y += int(velocity_y)

        on_ground = False

        for platform in platforms:
            if player.colliderect(platform):
                if velocity_y >= 0:
                    player.bottom = platform.top
                    velocity_y = 0
                    on_ground = True
                elif velocity_y < 0:
                    player.top = platform.bottom
                    velocity_y = 0

        player.x = max(0, min(player.x, world_width-player.width))

        for coin in coins[:]:
            if player.colliderect(coin):
                coins.remove(coin)
                score += 10

        for enemy in enemies[:]:
            enemy["rect"].x += enemy["direction"] * 2

            if enemy["rect"].x < 500 or enemy["rect"].x > 2900:
                enemy["direction"] *= -1

            if player.colliderect(enemy["rect"]):
                if velocity_y > 0 and player.bottom < enemy["rect"].centery + 10:
                    enemies.remove(enemy)
                    velocity_y = -9
                else:
                    lives -= 1
                    player.x = max(0, player.x-100)
                    player.y = 300
                    velocity_y = 0

                    if lives <= 0:
                        game_state = "gameover"

                    break

        if player.y > H+100:
            lives -= 1
            player.x = max(0, player.x-100)
            player.y = 300
            velocity_y = 0

            if lives <= 0:
                game_state = "gameover"

        if player.x > world_width-100:
            game_state = "win"

        camera = max(0, min(player.x-W//2, world_width-W))

        # Plataformas
        for platform in platforms:
            r = platform.move(-camera, 0)
            pygame.draw.rect(screen, (105, 210, 110), r,
                             border_radius=8)
            pygame.draw.rect(screen, (115, 75, 45),
                             (r.x, r.y+10, r.width, r.height-10))

        # Moedas
        for coin in coins:
            draw_coin(coin)

        # Inimigos
        for enemy in enemies:
            draw_enemy(enemy["rect"])

        # Personagem
        p = player.move(-camera, 0)
        draw_player(p.x, p.y)

        # Interface
        draw_text(f"MOEDAS: {score}", 20, 15, GOLD)
        draw_text(f"VIDAS: {lives}", 200, 15, WHITE)

        draw_button(left_button, "<")
        draw_button(right_button, ">")
        draw_button(jump_button, "^")

    elif game_state == "menu":
        draw_background()

        draw_text("PIXEL QUEST", 250, 125, GOLD, bigfont)
        draw_text("UMA GRANDE AVENTURA!", 300, 205)
        draw_text("TOQUE NA TELA PARA JOGAR", 275, 285)

        draw_player(420, 330)

    elif game_state == "gameover":
        draw_background()
        draw_text("GAME OVER", 300, 160, RED, bigfont)
        draw_text("TOQUE PARA RECOMECAR", 280, 260)

    elif game_state == "win":
        draw_background()
        draw_text("VOCE VENCEU!", 260, 150, GOLD, bigfont)
        draw_text(f"MOEDAS: {score}", 370, 240)
        draw_text("TOQUE PARA JOGAR NOVAMENTE", 245, 300)

    pygame.display.flip()

pygame.quit()
sys.exit()

