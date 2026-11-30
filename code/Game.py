

#!/usr/bin/python
# -*- coding: utf-8 -*-

import pygame

from code.Menu import Menu
from code.Level import Level


class Game:

    def __init__(self):
        pygame.init()
        self.final_score = 0
        pygame.mixer.init()

        self.window = pygame.display.set_mode(
            size=(800, 600)
        )

        pygame.display.set_caption("Cosmic Warriors")

        pygame.mixer.music.load(
            "assets/audio/8bit-spaceshooter.mp3"
        )

        pygame.mixer.music.set_volume(0.4)
        pygame.mixer.music.play(-1)

    def show_victory(self):
        title_font = pygame.font.Font(None, 64)
        text_font = pygame.font.Font(None, 32)

        waiting = True

        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return "EXIT"

                if event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        waiting = False

            self.window.fill((5, 5, 30))

            title = title_font.render(
                "YOU WIN!", True, (0, 255, 255)
            )
            message = text_font.render(
                "Congratulations, Space Warriors!",
                True,
                (255, 255, 255)
            )
            instruction = text_font.render(
                "Press ENTER to return to menu.",
                True, (180, 180, 180)
            )

            self.window.blit(
                title, title.get_rect(center=(400, 220))
            )
            self.window.blit(
                message, message.get_rect(center=(400, 300))
            )
            self.window.blit(
                instruction, instruction.get_rect(center=(400, 380))
            )

            pygame.display.update()
            pygame.time.Clock().tick(60)


        return "MENU"


    def show_game_over(self, score=0):
        title_font = pygame.font.Font(None, 64)
        text_font = pygame.font.Font(None, 36)
        clock = pygame.time.Clock()
        waiting = True

        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "EXIT"

                if event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_RETURN, pygame.K_ESCAPE):
                        waiting = False

            self.window.fill((25, 0, 10))

            title = title_font.render(
                "GAME OVER", True, (255, 70, 70)
            )
            score_text = text_font.render(
                f"Pontuacao final: {score}",
                True, (255, 255, 255)
            )
            instruction = pygame.font.Font(None, 28).render(
                "Press ENTER to return to menu",
                True,
                (180, 180, 180)
            )

            self.window.blit(
                title, title.get_rect(center=(400, 210))
            )
            self.window.blit(
                score_text, score_text.get_rect(center=(400, 300))
            )
            self.window.blit(
                instruction, instruction.get_rect(center=(400, 390))
            )

            pygame.display.update()
            clock.tick(60)

        return "MENU"



    def show_score(self, score=0):
        title_font = pygame.font.Font(None, 64)
        text_font = pygame.font.Font(None, 40)

        waiting = True
        clock = pygame.time.Clock()

        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "EXIT"

                if event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_RETURN, pygame.K_ESCAPE):
                        waiting = False

            self.window.fill((5, 5, 30))

            title = title_font.render(
                "SCORE", True, (0, 255, 255)
            )
            score_text = text_font.render(
                f"Pontuacao: {score}", True, (255, 255, 255)
            )
            instruction = pygame.font.Font(None, 28).render(
                "Pressione ENTER para voltar ao menu",
                True, (180, 180, 180)
            )

            self.window.blit(
                title, title.get_rect(center=(400, 200))
            )
            self.window.blit(
                score_text, score_text.get_rect(center=(400, 300))
            )
            self.window.blit(
                instruction, instruction.get_rect(center=(400, 400))
            )

            pygame.display.update()
            clock.tick(60)

        return "MENU"



    def run(self):
        menu = Menu(self.window)

        while True:
            action = menu.run()

            if action == "EXIT":
                break

            elif action == "NEW GAME":
                level_number = 1
                self.final_score = 0

                while level_number <= 2:
                    level = Level(
                        self.window,
                        level_number=level_number
                    )

                    result = level.run()

                    self.final_score += level.score

                    if result == "EXIT":
                        pygame.quit()
                        return

                    elif result == "GAME OVER":
                        result = self.show_game_over(self.final_score)

                        if result == "EXIT":
                            pygame.quit()
                            return

                        menu = Menu(self.window)
                        break

                    elif result == "NEXT LEVEL":
                        print("Parabéns! Próximo nível")
                        level_number += 1


                    elif result == "YOU WIN":

                        result = self.show_victory()

                        if result == "EXIT":
                            pygame.quit()

                            return

                        break

                    else:
                        break


            elif action == "SCORE":

                result = self.show_score(self.final_score)

                if result == "EXIT":
                    break

                menu = Menu(self.window)

        pygame.quit()



