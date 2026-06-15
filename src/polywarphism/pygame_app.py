"""Pygame arayüzü."""

from __future__ import annotations

import sys
from typing import Tuple

from .game import LordsGame

CELL_SIZE = 46
GRID_SIZE = 16
PANEL_HEIGHT = 90
SCREEN_SIZE = (CELL_SIZE * GRID_SIZE, CELL_SIZE * GRID_SIZE + PANEL_HEIGHT)

WHITE = (245, 245, 245)
BLACK = (25, 25, 25)
GRAY = (190, 190, 190)
BLUE = (90, 140, 230)
RED = (220, 90, 90)
GREEN = (90, 180, 120)
ORANGE = (230, 170, 80)
PURPLE = (160, 110, 220)

TEAM_COLORS = {
    "Oyuncu 1": BLUE,
    "Oyuncu 2": RED,
    "Yapay Zeka": PURPLE,
}


def _draw_text(screen, font, text: str, pos: Tuple[int, int], color=BLACK) -> None:
    surface = font.render(text, True, color)
    screen.blit(surface, pos)


def run() -> None:
    try:
        import pygame
    except ImportError as exc:
        raise SystemExit("Pygame kurulu değil. Kurmak için: python -m pip install pygame") from exc

    pygame.init()
    screen = pygame.display.set_mode(SCREEN_SIZE)
    pygame.display.set_caption("Lords of the Polywarphism")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 26)
    small_font = pygame.font.Font(None, 22)

    game = LordsGame.demo_oyunu_olustur()
    son_olay = "Space: tur ilerlet | R: sıfırla | Esc: çıkış"

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                if event.key == pygame.K_r:
                    game = LordsGame.demo_oyunu_olustur()
                    son_olay = "Oyun sıfırlandı."
                if event.key == pygame.K_SPACE:
                    olaylar = game.otomatik_tur_oyna()
                    son_olay = olaylar[-1] if olaylar else "Tur oynandı."

        screen.fill(WHITE)

        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                rect = pygame.Rect(col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(screen, GRAY, rect, 1)

        for savasci in game.dunya.savascilar():
            if savasci.konum is None:
                continue
            x, y = savasci.konum
            rect = pygame.Rect(x * CELL_SIZE + 4, y * CELL_SIZE + 4, CELL_SIZE - 8, CELL_SIZE - 8)
            color = TEAM_COLORS.get(savasci.takim or "", ORANGE)
            pygame.draw.rect(screen, color, rect, border_radius=8)
            _draw_text(screen, font, savasci.sembol, (x * CELL_SIZE + 16, y * CELL_SIZE + 13), WHITE)
            _draw_text(screen, small_font, str(savasci.can), (x * CELL_SIZE + 4, y * CELL_SIZE + 1), BLACK)

        panel_y = CELL_SIZE * GRID_SIZE
        pygame.draw.rect(screen, (230, 230, 230), (0, panel_y, SCREEN_SIZE[0], PANEL_HEIGHT))
        _draw_text(screen, font, "Lords of the Polywarphism", (12, panel_y + 10))
        _draw_text(screen, small_font, son_olay, (12, panel_y + 38))
        kazanan = game.kazanan()
        if kazanan:
            _draw_text(screen, font, f"Kazanan: {kazanan}", (12, panel_y + 62), GREEN)
        else:
            _draw_text(screen, small_font, f"Tur: {game.tur}", (SCREEN_SIZE[0] - 90, panel_y + 38))

        pygame.display.flip()
        clock.tick(30)


if __name__ == "__main__":
    run()
