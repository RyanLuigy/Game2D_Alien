import pygame
from bullet import Bullet


class BulletManager():
    """Classe responsável por gerenciar os projéteis disparados pela nave."""
    def __init__(self, screen, settings, ship) -> None:
        self.screen = screen
        self.settings = settings
        self.ship = ship
        self.bullets = pygame.sprite.Group() # Cria um grupo para armazenar os projéteis disparados pela nave

    def _fire_bullet(self):
        if(len(self.bullets) < self.settings.bullet_allowed): # Verifica se o número de projéteis na tela excede o limite permitido
                    new_bullet = Bullet(self.screen, self.settings, self.ship) # Cria um novo projétil
                    # Aqui seria necessário adicionar o novo projétil a um grupo de projéteis para que ele possa ser atualizado e desenhado na tela 
                    self.bullets.add(new_bullet) # Adiciona o novo projétil ao grupo de projéteis

    def _update_bullets(self) -> None:
        """Atualiza a posição dos projéteis e se livra dos projéteis antigos."""
        self.bullets.update() # Atualiza a posição de cada projétil no grupo de projéteis
        self._remove_offscreen_bullets() # Remove os projéteis que saíram da tela

    def _remove_offscreen_bullets(self) -> None:
        """Remove os projéteis que saíram da tela."""
        for bullet in self.bullets.copy(): # Verifica se algum projétil saiu da tela
            if bullet.rect.bottom <= 0: # Se o projétil saiu da tela (parte inferior do retângulo do projétil é menor ou igual a 0)
                self.bullets.remove(bullet) # Remove o projétil do grupo de projéteis

    def _check_bullet_alien_collisions(self, aliens) -> None:
        """Verifica se algum projétil atingiu um alienígena e remove ambos em caso de colisão."""
        pygame.sprite.groupcollide(self.bullets, aliens, True, True) # Verifica as colisões entre os projéteis e os alienígenas, removendo ambos quando uma colisão é detectada
