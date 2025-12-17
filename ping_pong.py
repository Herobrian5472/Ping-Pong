import pygame, sys
import random
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# INICIALIZAR
pygame.init()
pygame.mixer.init()

# COLORES
COLOR_NEGRO = (0, 0, 0)
COLOR_BLANCO = (255, 255, 255)
COLOR_ROSA = (255, 50, 200)

# PANTALLA
PANTALLA = pygame.display.set_mode((1200, 600))
pygame.display.set_caption("Ping Pong")

# PALETAS
PALETA_1 = pygame.Rect((0, 300), (15, 70))
PALETA_2 = pygame.Rect((1185, 300), (15, 70))

# PELOTA
pos_x, pos_y = 600, 300
radio = 15
PELOTA_RECT = pygame.Rect(pos_x - radio, pos_y - radio, radio*2, radio*2)

# VELOCIDAD
VELOCIDAD_PALETAS = 5
MOV_X = 5
MOV_Y = 5

# TEXTO FONDO
FUENTE_ARIAL = pygame.font.SysFont("Arial", 35, 1, 1)
TEXTO = FUENTE_ARIAL.render("Juego de ping-pong", 1, COLOR_ROSA)

# SONIDOS
pygame.mixer.music.load("SOUNDTRACK.ogg")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)  # -1 = loop infinito

GOLPE_1 = pygame.mixer.Sound("paleta1_song.ogg")
GOLPE_2 = pygame.mixer.Sound("paleta2_song.ogg")


# RELOJ
reloj = pygame.time.Clock()

# BUCLE PRINCIPAL
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

    keys = pygame.key.get_pressed()

    # MOVIMIENTO PALETAS
    if keys[pygame.K_w] and PALETA_1.top > 0:
        PALETA_1.y -= VELOCIDAD_PALETAS
    if keys[pygame.K_s] and PALETA_1.bottom < 600:
        PALETA_1.y += VELOCIDAD_PALETAS
    if keys[pygame.K_UP] and PALETA_2.top > 0:
        PALETA_2.y -= VELOCIDAD_PALETAS
    if keys[pygame.K_DOWN] and PALETA_2.bottom < 600:
        PALETA_2.y += VELOCIDAD_PALETAS

    # PREDECIR NUEVA POSICIÓN
    nueva_x = pos_x + MOV_X
    nueva_y = pos_y + MOV_Y
    next_rect = pygame.Rect(nueva_x - radio, nueva_y - radio, radio*2, radio*2)

    # REBOTE CON PALETAS
    if MOV_X < 0 and PELOTA_RECT.colliderect(PALETA_1):
        MOV_X *= -1
        pos_x = PALETA_1.right + radio # ALEJA LA PELOTA PARA EVITAR QUE SE CLAVE EN LA PALETA
        GOLPE_1.play()
        
    if MOV_X > 0 and PELOTA_RECT.colliderect(PALETA_2):
        MOV_X *= -1
        pos_x = PALETA_2.left - radio # LO MISMO PERO DEL OTRO LADO
        GOLPE_2.play()

    # REBOTE CON BORDES SUPERIOR E INFERIOR
    if nueva_y - radio <= 0 or nueva_y + radio >= 600:
        MOV_Y *= -1

    # ACTUALIZAR POSICIÓN FINAL
    pos_x = nueva_x
    pos_y = nueva_y
    PELOTA_RECT.center = (pos_x, pos_y)

    # DIBUJO
    PANTALLA.fill(COLOR_NEGRO)
    pygame.draw.rect(PANTALLA, COLOR_BLANCO, PALETA_1)
    pygame.draw.rect(PANTALLA, COLOR_BLANCO, PALETA_2)
    pygame.draw.circle(PANTALLA, COLOR_BLANCO, (pos_x, pos_y), radio)
    # DIBUJAR TEXTO EN EL FONDO
    PANTALLA.blit(TEXTO, (450, 300))
    pygame.display.flip()
    reloj.tick(60)
