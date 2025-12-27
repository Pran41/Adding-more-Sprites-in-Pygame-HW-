import pygame, random

pygame.init()
screen = pygame.display.set_mode((500, 500))

player = pygame.Rect(250, 400, 30, 30)
enemies = [pygame.Rect(random.randint(0,470), random.randint(0,300), 30, 30) for _ in range(7)]
score = 0

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT and pygame.K_a] and player.x > 0:
        player.x -= 0.9
    if keys[pygame.K_RIGHT and pygame.K_d] and player.x < 470:
        player.x += 0.9
    if keys[pygame.K_UP and pygame.K_w] and player.y > 0:
        player.y -= 0.9
    if keys[pygame.K_DOWN and pygame.K_s] and player.y < 470:
        player.y += 0.9

    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (0, 255, 0), player)
    
    for enemy in enemies[:]:
        pygame.draw.rect(screen, (255, 0, 0), enemy)
        if player.colliderect(enemy):
            score += 1
            enemies.remove(enemy)
            enemies.append(pygame.Rect(random.randint(0,470), random.randint(0,300), 30, 30))
    
    font = pygame.font.SysFont(None, 36)
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))
    
    pygame.display.flip()