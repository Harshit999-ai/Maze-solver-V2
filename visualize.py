import pygame
import time
class Visualizer:
    def __init__(visualizer,Screen_width,Screen_height):
        pygame.init()
        W,H = Screen_width,Screen_height
        visualizer.screen = pygame.display.set_mode((W,H))
        visualizer.Running = True

    def Run(visualizer,color):
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                visualizer.Running = False
        pygame.display.flip()
        print(color)
    @staticmethod
    def Quit():
        print("Visualizer closed succesfuly")
        pygame.quit()


UI = Visualizer(800,500)
UI.Run('black')



