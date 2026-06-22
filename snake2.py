import pygame

pygame.init()

# Ventana
ANCHO = 700
ALTO = 500

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Snake Game - Menú")

# Colores
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
VERDE = (0, 255, 0)
AMARILLO = (255, 255, 0)

# Fuentes
titulo = pygame.font.SysFont("Arial", 45)
texto = pygame.font.SysFont("Arial", 28)
info = pygame.font.SysFont("Arial", 22)

reloj = pygame.time.Clock()

mensaje = "Seleccione una opción"


def escribir(texto_mostrar, fuente, color, x, y):
    texto_render = fuente.render(texto_mostrar, True, color)
    pantalla.blit(texto_render, (x, y))


ejecutando = True

while ejecutando:

    pantalla.fill(NEGRO)

    # Título
    escribir("SNAKE GAME", titulo, VERDE, 220, 40)

    # Opciones
    escribir("1. Iniciar Juego", texto, BLANCO, 80, 150)
    escribir("2. Instrucciones", texto, BLANCO, 80, 200)
    escribir("3. Créditos", texto, BLANCO, 80, 250)
    escribir("4. Salir", texto, BLANCO, 80, 300)

    # Cuadro de información
    pygame.draw.rect(pantalla, BLANCO, (350, 130, 300, 260), 2)

    escribir("Información:", texto, AMARILLO, 400, 145)

    lineas = mensaje.split("\n")

    y = 180
    for linea in lineas:
        escribir(linea, info, BLANCO, 370, y)
        y += 25

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            ejecutando = False

        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_1:
                mensaje = (
                    "INICIAR JUEGO\n\n"
                    "Aqui comenzara\n"
                    "la partida del\n"
                    "Snake Game."
                )

            elif evento.key == pygame.K_2:
                mensaje = (
                    "INSTRUCCIONES\n\n"
                    "Mover con las\n"
                    "flechas del teclado.\n"
                    "Come la comida\n"
                    "y evita chocar."
                )

            elif evento.key == pygame.K_3:
                mensaje = (
                    "CREDITOS\n\n"
                    "Desarrollado por:\n"
                    "Gabriel David\n"
                    "Soledispa Mendoza"
                )

            elif evento.key == pygame.K_4:
                ejecutando = False

    pygame.display.update()
    reloj.tick(60)

pygame.quit()