import pygame

class GameRenderer:
    """Classe responsável por renderizar os elementos do jogo na tela."""
    def __init__(self, screen, settings, bg_color, ship, aliens, bullets) -> None:
        self.screen = screen
        self.settings = settings
        self.bg_color = bg_color
        self.ship = ship
        self.aliens = aliens
        self.bullets = bullets

    def _render_screen(self) -> None:
        """Redesenha a tela a cada passagem pelo laço principal."""
        self.screen.fill(self.bg_color) 
        self.ship.blitme() # Redesenha a nave em sua posição atual
        self.aliens.draw(self.screen) # Desenha os alienígenas presentes no grupo de alienígenas na tela
        self._draw_bullets()
        pygame.display.flip()

    def _draw_bullets(self) -> None:
        """Desenha os projéteis na tela."""
        for bullet in self.bullets.sprites(): # Desenha cada projétil presente no grupo de projéteis na tela
            bullet.draw_bullet()