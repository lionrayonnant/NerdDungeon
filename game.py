import pygame
from entities.joueur import Joueur
from entities.arme import Arme
from entities.ennemi import Monstre

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
pygame.font.init()
FONT = pygame.font.SysFont('Arial', 20)  # police Arial, taille 20

# création du joueur
epee = Arme(5, "Épée")
lance = Arme(7, "Lance")
joueur = Joueur(400, 300, 100, sprite_path="sprites/player-run3.png", arme=epee, nom="Arthur")
ennemi =  Monstre(600, 700, 150, sprite_path="sprites/crab-walk3.png", arme=lance, nom="Blorblorg")

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    screen.fill((30,30,30))

    if joueur.is_alive():
        joueur.draw(screen)
        joueur.draw_info(screen, FONT)
        joueur.update(keys)
        if keys[pygame.K_a]:

            joueur.try_attack(ennemi)

    if ennemi.is_alive():
        ennemi.draw(screen)
        ennemi.draw_info(screen, FONT)
        ennemi.update(joueur)
        ennemi.try_attack(joueur)

    pygame.display.flip()
    clock.tick(60)
    
pygame.quit()