
#!/usr/bin/python
# -*- coding: utf-8 -*-

import pygame

from code.Background import Background


class Menu:

    def __init__(self, window):
        self.window = window
        self.background = Background(window)

        self.title_font = pygame.font.Font(None, 72)
        self.option_font = pygame.font.Font(None, 42)
        self.controls_font = pygame.font.Font(None, 25)

        self.options = [
            "NEW GAME",
            "SCORE",
            "EXIT",
        ]

        self.selected_option = 0

    def run(self):
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return "EXIT"

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_UP:
                    self.selected_option = (
                        self.selected_option - 1
                    ) % len(self.options)

                elif event.key == pygame.K_DOWN:
                    self.selected_option = (
                        self.selected_option + 1
                    ) % len(self.options)

                elif event.key == pygame.K_RETURN:
                    return self.options[self.selected_option]

        self.background.draw()

        title = self.title_font.render(
            "COSMIC WARRIORS",
            True,
            (0, 255, 255)
        )

        title_rect = title.get_rect(
            center=(400, 130)
        )

        self.window.blit(title, title_rect)

        for index, option in enumerate(self.options):

            color = (
                (0, 255, 255)
                if index == self.selected_option
                else (255, 255, 255)
            )

            text = self.option_font.render(
                option,
                True,
                color
            )

            text_rect = text.get_rect(
                center=(400, 280 + index * 65)
            )

            self.window.blit(text, text_rect)

        controls = self.controls_font.render(
            "ARROWS: Navigate  |  ENTER: Select",
            True,
            (255, 255, 255)
        )

        controls_rect = controls.get_rect(
            center=(400, 520)
        )

        self.window.blit(controls, controls_rect)

        pygame.display.update()
        return None



