
#!/usr/bin/python
# -*- coding: utf-8 -*-

import pygame


class EntityMediator:

    explosion_sound = None

    @staticmethod
    def load_sounds():
        if EntityMediator.explosion_sound is None:
            EntityMediator.explosion_sound = pygame.mixer.Sound(
                "assets/audio/universfield-cartoon-explosion-567193.mp3"
            )
            EntityMediator.explosion_sound.set_volume(0.45)

    @staticmethod
    def verify_collision(player_shots, enemy_shots, enemies, player):
        score = 0
        lives_lost = 0

        # Carrega o som depois da inicialização do mixer
        EntityMediator.load_sounds()

        # Tiros do jogador atingindo inimigos
        for shot in player_shots[:]:
            for enemy in enemies[:]:
                if shot.rect.colliderect(enemy.rect):
                    if shot in player_shots:
                        player_shots.remove(shot)

                    if enemy in enemies:
                        enemies.remove(enemy)
                        EntityMediator.explosion_sound.play()

                    score += 5
                    break

        # Tiros inimigos atingindo o jogador
        for shot in enemy_shots[:]:
            if shot.rect.colliderect(player.rect):
                if shot in enemy_shots:
                    enemy_shots.remove(shot)

                lives_lost += 1

        return score, lives_lost

