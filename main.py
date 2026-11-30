import pygame

print("setup start")
pygame.init()
window = pygame.display.set_mode((800, 600))
print("setup end")

print("loop start")
while True:
    # confere todos os eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit() #fecha a janela
            quit() # encerra o pygame