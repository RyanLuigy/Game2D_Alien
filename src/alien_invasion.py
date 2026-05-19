import sys 
import pygame

from settings import Settings
from ship import Ship
from BulletManager import BulletManager
from FleetManager import FleetManager
from GameEventHandler import GameEventHandler
from GameRenderer import GameRenderer

from fast_alien import FastAlien

class AlienInvasion:
    """Gerencia o jogo e seus comportamentos."""

    def __init__(self):
        """Construtor da classe que inicializa o jogo e cria os recursos básicos"""
        pygame.init()
        self.settings = Settings()

        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion")
        
        self.ship = Ship(self.screen, self.settings) # Criando uma instância da classe Ship para representar a nave espacial
        self.bg_color = self.settings.bg_color # Mudando a cor do plano de fundo em RGB
        
        self.bullet_manager = BulletManager(self.screen, self.settings, self.ship) # Criando uma instância da classe BulletManager para gerenciar os projéteis disparados pela nave    
        self.fleet_manager = FleetManager(self.screen, self.settings, self.ship, FastAlien) # Criando uma instância da classe FleetManager para gerenciar a frota de alienígenas presente no jogo
        self.event_handler = GameEventHandler(self.ship, self.bullet_manager) # Criando uma instância da classe GameEventHandler para lidar com os eventos do jogo, como entradas do usuário e colisões
        self.renderer = GameRenderer(self.screen, self.settings, self.bg_color, self.ship, self.fleet_manager.aliens, self.bullet_manager.bullets) # Criando uma instância da classe GameRenderer para renderizar os elementos do jogo na tela


    def _update_game_state(self) -> None:
        """Atualiza a posição da nave, dos projéteis e dos alienígenas."""
        self.ship.update() # Atualiza a posição da nave com base na variável de controle
        self.bullet_manager._update_bullets() # Atualiza a posição dos projéteis e se livra dos projéteis antigos
        self.bullet_manager._check_bullet_alien_collisions(self.fleet_manager.aliens) # Verifica colisões entre balas e aliens
        self.fleet_manager._update_aliens() # Verifica se algum alienígena atingiu a borda da tela e, em caso afirmativo, muda a direção da frota e move os alienígenas para baixo, e atualiza a posição de cada alienígena no grupo de alienígenas
        self.fleet_manager._check_ship_collisions() # Verifica se algum alienígena colidiu com a nave e, em caso afirmativo, trata a colisão

    def run_game(self):
        """Cria um laço de repetição para a tela sempre ficar visível até
        que o usuário decida fechar a janela."""
        
        self.fleet_manager.create_fleet() # Cria a frota de alienígenas para ser desenhada na tela
                
        while True:
            self.event_handler._check_events() # Verifica os eventos de teclado e mouse
            self._update_game_state() # Atualiza a posição da nave, dos projéteis e dos alienígenas
            self.renderer._render_screen() # Redesenha a tela a cada passagem pelo laço principal
    
if __name__ == '__main__':
    alien_invasion = AlienInvasion()
    alien_invasion.run_game()
