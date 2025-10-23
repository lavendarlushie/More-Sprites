import pygame
import random
pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Player (Circle) and Enemies")

player_pos = [400, 300]
player_radius = 25
enemies = [pygame.Rect(random.randint(0, 750), random.randint(0, 550), 50, 50) for _ in range(7)]

clock = pygame.time.Clock()
score = 0
font = pygame.font.Font(None, 36)
speed = 5
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_pos[0] -= speed
    if keys[pygame.K_RIGHT]:
        player_pos[0] += speed
    if keys[pygame.K_UP]:
        player_pos[1] -= speed
    if keys[pygame.K_DOWN]:
        player_pos[1] += speed

    screen.fill((30, 30, 30))

    player_rect = pygame.Rect(player_pos[0] - player_radius, player_pos[1] - player_radius,
                              player_radius * 2, player_radius * 2)

    for enemy in enemies:
        if player_rect.colliderect(enemy):
            score += 1
            enemy.x = random.randint(0, 750)
            enemy.y = random.randint(0, 550)
        pygame.draw.rect(screen, (200, 50, 50), enemy)

    pygame.draw.circle(screen, (50, 200, 50), player_pos, player_radius)

    text = font.render("Score: " + str(score), True, (255, 255, 255))
    screen.blit(text, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
