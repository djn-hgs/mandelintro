import random
import mandelbrot
import pygame


def main():
    pygame.init()
    WIDTH = 900
    HEIGHT = 600
    FACTOR = 2
    ZOOM = 4
    ITER = 500

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Mandelbrot")
    clock = pygame.time.Clock()

    mandel = mandelbrot.Mandelbrot(WIDTH // FACTOR, HEIGHT // FACTOR, max_iter=ITER)

    running = True
    refresh = True

    while running:
        #dt = clock.tick(120)  # lock FPS for smooth dragging
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
                refresh = True

                zpos = mandel.window_to_argand(screen, pygame.mouse.get_pos())
                mandel.zoom_out(ZOOM / 2, *zpos)

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                refresh = True

                zpos = mandel.window_to_argand(screen, pygame.mouse.get_pos())
                mandel.zoom_in(ZOOM, *zpos)

        if refresh:
            refresh = False
            screen.fill((0,0,0))

            # mandel.draw(screen)
            mandel.draw_numpy(screen)

            pygame.display.flip()


if __name__ == "__main__":
    main()