import pygame
import random

class Player:
    def __init__(self, screen, m_pos, m_button, choice ):
        self.screen = screen
        self.mos_pos = m_pos
        self.mos_button = m_button

# 1 is rock, 2 is paper, 3 is scissor, 0 is none 
        self.choice = choice
    
    def create_box(self, x , y , width, height, color):
        rect = pygame.Rect(x , y , width, height)
        
        return pygame.draw.rect(self.screen, color, rect)
    
    def update(self):
        rock = self.create_box( 150, 500, 200, 200, "red")
        
        paper = self.create_box( 400, 500, 200, 200, "green")
        
        scissor = self.create_box( 650, 500, 200, 200, "blue")

        
        if rock.collidepoint(self.mos_pos) and self.mos_button[0]:
            self.choice = 1
            print("rock")

        if paper.collidepoint(self.mos_pos) and self.mos_button[0]:
            self.choice = 2
            print("Paper")
        
        if scissor.collidepoint(self.mos_pos) and self.mos_button[0]:
            self.choice = 3
            print("scissor")

    def choice_func(self):
        return self.choice        

class AI:
    def __init__(self, screen, P_choice ):
        self.screen = screen

        self.player_choice = P_choice
        self.choice = 1

        self.rock_y = 100
        self.paper_y = 100
        self.scissor_y = 100
    
    def choice_func(self):
        self.choice = random.randint( 1, 3 )
        return self.choice

    def create_box(self, x , y , width, height, color):
        rect = pygame.Rect(x , y , width, height)
        
        return pygame.draw.rect(self.screen, color, rect)
    
    def choice_shown(self, choice):
        if choice == 1:
            self.paper_y += 100
        else:
            self.paper_y = 500
                
    
        if choice == 2:
            self.rock_y += 100
        else:
            self.rock_y = 500
                
        if choice == 3:
            self.scissor_y += 100
        else:
          self.scissor_y = 500

    def choice_shown_delay(self):
        pygame.time.delay(1900)

    def update(self):
        rock = self.create_box( 150, self.rock_y, 200, 200, "red")
        
        paper = self.create_box( 400, self.paper_y, 200, 200, "green")
        
        scissor = self.create_box( 650, self.scissor_y, 200, 200, "blue")


        self.choice_func()

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1000, 700)) # the screen dimension
        self.clock = pygame.time.Clock()
    
    def game(self):
        # Player(self.screen, mouse_position, mouse_button).update()
        P_choice = 0
        choice = 0
        while True:
            # the closing function
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            
            self.screen.fill('black')
#  all the other stuff go here 
            mouse_button = pygame.mouse.get_pressed()
            mouse_position = pygame.mouse.get_pos()


            Player(self.screen, mouse_position, mouse_button, P_choice).update()

            AI(self.screen, choice).update()

            pygame.display.flip() # updates every frame
            # fps
            self.clock.tick(60)

        pygame.quit()

# game running 
Game().game()