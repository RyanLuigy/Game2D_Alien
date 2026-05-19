import sys
import pygame

class GameEventHandler():
    """Classe responsável por lidar com os eventos do jogo, como entradas do usuário e colisões."""
    def __init__(self, ship, bullet_manager) -> None:
        self.ship = ship
        self.bullet_manager = bullet_manager

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN: # Detecta quando uma tecla é pressionada
                self._handle_keydown(event) # Chama o método para lidar com as teclas
            # Verifica se a tecla pressionada é a barra de espaço
            elif event.type == pygame.KEYUP: # Detecta quando uma tecla é liberada
                self._handle_keyup(event) # Chama o método para lidar com as teclas liberadas

    def _handle_keydown(self, event: pygame.event.Event) -> None:
        if event.key == pygame.K_RIGHT: # Verifica se a tecla pressionada é a seta para a direita
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT: # Verifica se a tecla pressionada é a seta para a esquerda
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            self.bullet_manager._fire_bullet() # Chama o método para disparar um projétil
    
    def _handle_keyup(self, event: pygame.event.Event) -> None:
        if event.key == pygame.K_RIGHT: # Verifica se a tecla liberada é a seta para a direita
                        self.ship.moving_right = False
        elif event.key == pygame.K_LEFT: # Verifica se a tecla liberada é a seta para a esquerda
            self.ship.moving_left = False