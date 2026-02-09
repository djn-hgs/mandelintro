import numpy as np
import pygame



class Mandelbrot:
    def __init__(self, width, height, max_iter = 200):
        self.xmin = -2
        self.xmax = 1
        self.ymax = height / width * (self.xmax - self.xmin) / 2
        self.ymin = - self.ymax
        self.width = width
        self.height = height
        self.max_iter = max_iter

    @staticmethod
    def mandel_iter(cx, cy, max_iter) -> int:
        i = 0

        zx = 0
        zy = 0

        while i <= max_iter and zx * zx + zy * zy <= 4:

            i += 1

            zx, zy = zx * zx - zy * zy + cx, 2 * zx * zy + cy

        return i

    def draw(self, screen):
        c_width = screen.get_width() / self.width
        c_height = screen.get_height() / self.height

        for i in range(self.width):
            for j in range(self.height):
                x = self.xmin + i * (self.xmax - self.xmin) / self.width
                y = self.ymin + j * (self.ymax - self.ymin) / self.height

                count = self.mandel_iter(x, y, self.max_iter)

                if count < self.max_iter:
                    val = int(255 * (self.max_iter - count) / self.max_iter)
                else:
                    val = 0

                col = (val, val, val)

                pygame.draw.rect(screen, col, (i * c_width, j * c_height, c_width, c_height))

    def draw_numpy(self, screen):
        c_width = screen.get_width() / self.width
        c_height = screen.get_height() / self.height

        re = np.linspace(self.xmin, self.xmax, num=self.width)
        im = np.linspace(self.ymin, self.ymax, num=self.height)

        CR = re[np.newaxis, :]
        CI = im[:, np.newaxis]

        ZR = np.zeros_like(CR)
        ZI = np.zeros_like(CI)

        M = np.zeros((self.height, self.width), dtype=np.int32)

        alive = np.ones((self.height, self.width), dtype=bool)

        ZR2 = ZR * ZR
        ZI2 = ZI * ZI

        for i in range(self.max_iter):

            ZR, ZI = ZR2 - ZI2 + CR, 2 * ZR * ZI + CI


            ZR2 = ZR * ZR
            ZI2 = ZI * ZI

            mag2 = ZR2 + ZI2

            newly_dead = mag2 > 4.0

            M[newly_dead & alive] = i

            alive &= ~newly_dead

            if not alive.any():
                break

        M[alive] = self.max_iter

        coords = np.argwhere(M != 0)

        for j,i in coords:
                count = M[j, i]

                if count < self.max_iter:
                    val = int(255 * (self.max_iter - count) / self.max_iter)

                    col = (val, val, val)

                    pygame.draw.rect(screen, col, (i * c_width, j * c_height, c_width, c_height))


    def window_to_argand(self, screen, pos):
        mx, my = pos

        return (self.xmin + mx / screen.get_width() * (self.xmax - self.xmin),
                self.ymin + my / screen.get_height() * (self.ymax - self.ymin))

    def centre(self):
        return (self.xmin + self.xmax) / 2, (self.ymin + self.ymax) / 2

    def zoom_in(self, scale, x, y):
        box_width = self.xmax - self.xmin
        box_height = self.ymax - self.ymin

        self.xmin = x - box_width / (2 * scale)
        self.xmax = x + box_width / (2 * scale)

        self.ymin = y - box_height / scale / 2
        self.ymax = y + box_height / scale / 2


    def zoom_out(self, scale, x, y):
        box_width = self.xmax - self.xmin
        box_height = self.ymax - self.ymin

        self.xmin = x - box_width * scale / 2
        self.xmax = x + box_width * scale / 2

        self.ymin = y - box_height * scale / 2
        self.ymax = y + box_height * scale / 2

    def recentre(self, x, y):
        cx, cy = self.centre()

        dx = x - cx
        dy = y - cy

        self.xmin += dx
        self.xmax += dx

        self.ymin += dy
        self.ymax += dy

