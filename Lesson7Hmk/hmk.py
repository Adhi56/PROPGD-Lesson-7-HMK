import pygame
import os

pygame.init()

WIDTH = 900
HEIGHT = 500
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Zombies")

WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (255,0,0)
YELLOW = (255,255,0)

BORDER = pygame.Rect(WIDTH // 2 - 5, 0, 10, HEIGHT)

HEALTH_FONT = pygame.font.SysFont('cosmicsans', 40)
WINNER_FONT = pygame.font.SysFont('cosmicsans', 100)

FPS = 60
VEL = 5
ORB_VEL = 7
MAX_ORB = 3
ZOMBIE_WIDTH, ZOMBIE_HEIGHT = 120, 120
HUMAN_WIDTH, HUMAN_HEIGHT = 60, 120

HUMAN_HIT = pygame.USEREVENT + 1
ZOMBIE_HIT = pygame.USEREVENT + 2

HUMAN_IMAGE = pygame.image.load(os.path.join('assets', 'human.png'))
HUMAN = pygame.transform.scale(HUMAN_IMAGE, (HUMAN_WIDTH, HUMAN_HEIGHT))

ZOMBIE_IMAGE = pygame.image.load(os.path.join('assets', 'zombie.png'))
ZOMBIE = pygame.transform.scale(ZOMBIE_IMAGE, (ZOMBIE_WIDTH, ZOMBIE_HEIGHT))

BACKGROUND = pygame.transform.scale(pygame.image.load(os.path.join('assets', 'background.jpg')), (WIDTH, HEIGHT))

def draw_window(human, zombie, human_orbs, zombie_orbs, human_health, zombie_health):
    WIN.blit(BACKGROUND, (0, 0))
    pygame.draw.rect(WIN, BLACK, BORDER)
    WIN.blit(HUMAN, (human.x, human.y))
    WIN.blit(ZOMBIE, (zombie.x, zombie.y))
    human_health_text = HEALTH_FONT.render("Health:" + str(human_health), 1, WHITE)
    WIN.blit(human_health_text, (700, 10))
    zombie_health_text = HEALTH_FONT.render("Health: " + str(zombie_health), 1, WHITE)
    WIN.blit(zombie_health_text, (10, 10))
    for orb in human_orbs:
        pygame.draw.circle(WIN, RED, orb, 5)
    for orb in zombie_orbs:
        pygame.draw.circle(WIN, YELLOW, orb, 5)
    pygame.display.update()

def zombie_handle_movement(keys_pressed, zombie):
    if keys_pressed[pygame.K_a] and zombie.x - VEL > 0:
        zombie.x -= VEL
    if keys_pressed[pygame.K_d] and zombie.x + VEL + zombie.width < BORDER.x:
        zombie.x += VEL
    if keys_pressed[pygame.K_w] and zombie.y - VEL > 0:
        zombie.y -= VEL
    if keys_pressed[pygame.K_s] and zombie.y + VEL + zombie.height < HEIGHT - 15:
        zombie.y += VEL

def human_handle_movement(keys_pressed, human):
    if keys_pressed[pygame.K_LEFT] and human.x - VEL > BORDER.x + BORDER.width:
        human.x -= VEL
    if keys_pressed[pygame.K_RIGHT] and human.x + VEL + human.width < WIDTH:
        human.x += VEL
    if keys_pressed[pygame.K_UP] and human.y - VEL > 0:
        human.y -= VEL
    if keys_pressed[pygame.K_DOWN] and human.y + VEL + human.height < HEIGHT - 15:
        human.y += VEL

def handle_orbs(zombie_orbs, human_orbs, zombie, human):
    for orb in zombie_orbs[:]:
        orb[0] += ORB_VEL
        if human.colliderect(pygame.Rect(orb[0], orb[1], 5, 5)):
            pygame.event.post(pygame.event.Event(HUMAN_HIT))
            zombie_orbs.remove(orb)
        elif orb[0] > WIDTH:
            zombie_orbs.remove(orb)
    for orb in human_orbs[:]:
        orb[0] -= ORB_VEL
        if zombie.colliderect(pygame.Rect(orb[0], orb[1], 5, 5)):
            pygame.event.post(pygame.event.Event(ZOMBIE_HIT))
            human_orbs.remove(orb)
        elif orb[0] < 0:
            human_orbs.remove(orb)

def draw_winner(text):
    draw_text = WINNER_FONT.render(text, 1, WHITE)
    WIN.blit(draw_text, (WIDTH / 2 - draw_text.get_width() / 2, HEIGHT / 2 - draw_text.get_height() / 2))
    pygame.display.update()
    pygame.time.delay(5000)

def main():
    human = pygame.Rect(700, 300, HUMAN_WIDTH, HUMAN_HEIGHT)
    zombie = pygame.Rect(100, 300, ZOMBIE_WIDTH, ZOMBIE_HEIGHT)
    human_orbs = []
    zombie_orbs = []
    human_health = 10
    zombie_health = 10

    clock = pygame.time.Clock()
    run = True
    while run:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                run = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_z and len(zombie_orbs) < MAX_ORB:
                    orb = [zombie.x + zombie.width, zombie.y + zombie.height // 2]
                    zombie_orbs.append(orb)
                if event.key == pygame.K_m and len(human_orbs) < MAX_ORB:
                    orb = [human.x, human.y + human.height // 2]
                    human_orbs.append(orb)
            if event.type == HUMAN_HIT:
                human_health -= 1
            if event.type == ZOMBIE_HIT:
                zombie_health -= 1
        
        winner_text = " "
        if human_health <= 0:
            winner_text = "ZOMBIE WINS"
        if zombie_health <= 0:
            winner_text = "HUMAN WINS"
        if winner_text != " ":
            draw_winner(winner_text)
            break

        key_pressed = pygame.key.get_pressed()
        zombie_handle_movement(key_pressed, zombie)
        human_handle_movement(key_pressed, human)
        handle_orbs(zombie_orbs, human_orbs, zombie, human)
        draw_window(human, zombie, human_orbs, zombie_orbs, human_health, zombie_health)
    main()

if __name__ == "__main__":
    main()
