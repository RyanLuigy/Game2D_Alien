import sys
import pygame
from alien import Alien
from fast_alien import FastAlien
from fast_alien import FastAlien

class FleetManager:
    """Responsável por criar e gerenciar a frota de alienígenas."""
    def __init__(self, screen, settings, ship, alien_class=Alien) -> None:
        self.screen = screen
        self.settings = settings
        self.ship = ship
        self.aliens = pygame.sprite.Group()
        self.alien_class = alien_class

    def create_fleet(self):
        """Cria uma frota de alienígenas."""
        # Cria um alienígena e calcula o número de alienígenas em uma linha
        # O espaçamento entre os alienígenas é igual a um alienígena
        alien = Alien(self.screen, self.settings)
        alien_width = alien.rect.width
        alien_height = alien.rect.height
        available_space_x = self.settings.screen_width - (2 * alien_width)
        number_aliens_x = available_space_x // (2 * alien_width)
        ship_height = self.ship.rect.height
        available_space_y = self.settings.screen_height - (3 * alien_height) - ship_height
        number_rows = available_space_y // (2 * alien_height)
        
        for row_number in range(number_rows):
            # Cria a primeira linha de alienígenas
            for alien_number in range(number_aliens_x):
                # Cria um alienígena e o posiciona na linha
                alien = Alien(self.screen, self.settings)
                alien.x = alien_width + 2 * alien_width * alien_number
                alien.rect.x = alien.x
                alien.y = alien_height + 2 * alien_height * row_number
                alien.rect.y = alien.y
                self.aliens.add(alien)
    
    
                
    def _check_fleet_edges(self) -> None:
        for alien in self.aliens.sprites():
                if alien.check_edges(): # Verifica se algum alienígena atingiu a borda da tela
                    self._change_fleet_direction() # Muda a direção da frota
                    break # Sai do loop após encontrar o primeiro alienígena que atingiu a borda da tela
    
    def _change_fleet_direction(self) -> None:
        for alien in self.aliens.sprites(): # Atualiza a posição de cada alienígena no grupo de alienígenas
            alien.rect.y += self.settings.fleet_drop_speed # Move cada alienígena para baixo com base na velocidade de descida da frota
        self.settings.fleet_direction *= -1 # Inverte a direção da frota para que os alienígenas se movam para o lado oposto na próxima atualização
        
    def _update_aliens(self) -> None:
        self._check_fleet_edges() # Verifica se algum alienígena atingiu a borda da tela e, em caso afirmativo, muda a direção da frota e move os alienígenas para baixo
        self.aliens.update() # Atualiza a posição de cada alienígena no grupo de alienígenas
 
    def _check_ship_collisions(self) -> None:
        """Verifica se algum alienígena colidiu com a nave."""
        if pygame.sprite.spritecollideany(self.ship, self.aliens): # Verifica se a nave colidiu com algum alienígena
                print("A nave foi atingida!") # Imprime uma mensagem no console indicando que a nave foi atingida
                sys.exit() # Encerra o jogo
