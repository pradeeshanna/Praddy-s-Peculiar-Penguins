#importing necessary modules
import pygame
import sys
import game

#colour variables
white = (255,255,255)
black = (0,0,0)
blue = (102, 158, 204)
light_blue = (179, 207, 230)
dark_blue = (49, 44, 145)
light_purple = (88, 83, 173)

#Class to create buttons
class Button:
    #Create with name, co-ordinate it is displayed at, and function it carries out when pressed
    def __init__(self, button_name, x, y, action):
        #All buttons drawn to the same dimensions
        self.rect = pygame.rect.Rect(x, y, 200, 50)
        self.button_name = button_name
        self.action = action

    #Draws the button onto the screen as a rectangle with text
    def draw(self):
        pygame.draw.rect(screen, light_purple, self.rect)
        pygame.draw.rect(screen, (white), self.rect, 2)
        text_surface = menu_font.render(self.button_name, True, (white))
        text_rect = text_surface.get_rect(center = self.rect.center)
        screen.blit(text_surface, text_rect)

#When this function is called it will display the back button, and if a mouse click is detected,
#it will return to the main menu page
def back_button():
    back_button = Button("Back", 70, 500, None)
    back_button.draw() 
    pygame.display.flip()
    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if back_button.rect.collidepoint(event.pos):   
                        return 
        pygame.display.flip()
        pygame.time.Clock().tick(30)

    
#When the start button is pressed, it will open the game file
def playGame():
     game.main()

#This is the fubction that happens when the leaderboard button is pressed
def leaderboard():
    #Loads the leaderbaord and takes the top 5 scores and orders them in descending order
    def load_leaderboard():
        try:
            with open("leaderboard.txt", "r") as f:
                lines = f.readlines()
                leaderboard = []
                for line in lines:
                    score, name = line.strip().split(",")
                    leaderboard.append((int(score), name))
                return sorted(leaderboard, reverse=True)[:5]
        except FileNotFoundError:
            return []
    leaderboard = load_leaderboard()

    #This displays the names and score on the leaderboard page, line by line   
    def leaderboard_display():
        for i, (score, name) in enumerate (leaderboard, start=1):
            text = game_font3.render(f'{i}. {name} {score}', True, (white))
            
            screen.blit(text, (200,150+i*30))


    screen.fill(dark_blue)
    game_font1 = pygame.font.SysFont("Andale Mono", 30)
    game_font3 = pygame.font.SysFont("Andale Mono", 25)

    #Displays the title
    title_text = "Leaderboard"
    title_render = game_font1.render(title_text, True, white)
    title_rect = title_render.get_rect(center=[width // 2, 120])

    screen.blit(title_render, title_rect)

    leaderboard_display()

    #Displays iceberg image at the bottom of the screen
    iceberg = pygame.image.load("assets/pictures/iceberg.png").convert()
    imageSize = (1000, 200)
    iceberg = pygame.transform.scale(iceberg, imageSize)
    screen.blit(iceberg, (0, height - 200))
    
    #Back button on leaderboard page
    back_button()

#Function that runs when rules button is pressed
def rules():
    screen.fill(dark_blue)
    game_font1 = pygame.font.SysFont("Andale Mono", 30)
    game_font2 = pygame.font.SysFont("Andale Mono", 18)

    title_text = "Rules"
    rules_text = [
        "AIM: Try to hit the penguin by varying launch angle and speed.",
        "SCORING: 10 points for a hit, 5 if you're close enough, and 0 if you're a failure.",
        "HINT: These penguins really are peculiar and have a tendancy to levitate. ",
        "Good Luck!!!"
    ]

    #Displays title and each line of the rules text
    title_render = game_font1.render(title_text, True, white)
    rules_render = [game_font2.render(rule, True, white) for rule in rules_text]

    title_rect = title_render.get_rect(center=[width // 2, 100])
    rules_rect = [rule.get_rect(center=[width // 2, 180 + i * 60]) for i, rule in enumerate(rules_render)]

    screen.blit(title_render, title_rect)
    for rule_render, rule_rect in zip(rules_render, rules_rect):
        screen.blit(rule_render, rule_rect)

    #Displays iceberg image at the bottom of the screen
    iceberg = pygame.image.load("assets/pictures/iceberg.png").convert()
    imageSize = (1000, 180)
    iceberg = pygame.transform.scale(iceberg, imageSize)
    screen.blit(iceberg, (0, height - 200))

    #Back button on rules page  
    back_button()

#Functions that runs when end button on main menu is pressed, displays thank you message, and quits game
def end():
    screen.fill(dark_blue)
    game_font = pygame.font.SysFont("Andale Mono", 60)
    game_text = game_font.render("Thank you for playing!", True, (white))
    game_rect = game_text.get_rect(center = (width//2, height//2))
    screen.blit(game_text, game_rect)

    pygame.display.update()
    pygame.time.delay(2000)
    pygame.quit()
    sys.exit()

    
pygame.init()
#Width and height of entire screen
width = 1000
height = 600

#Captions the window
menu_font = pygame.font.Font(None, 35)
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Praddy's Peculiar Penguins...")

penguin = pygame.image.load("assets/pictures/penguin.png").convert()

#Buttons with their name, co-ordinate displayed at, and function that should be carried out when pressed
start_button = Button("Start", ((width//2)-100) , 210, playGame)
rules_button = Button("Rules", ((width//2)-100), 280, rules)
leaderboard_button = Button("Leaderboard", ((width//2)-100), 350, leaderboard)
end_button = Button("End", ((width//2)-100), 420, end)

#Array of button names on the main menu
buttons = [start_button, rules_button, leaderboard_button, end_button]

running = True

#Main loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            #If button detects a click, will carry out function related to that specfic button
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1: #left click
                for button in buttons:
                    if button.rect.collidepoint(event.pos):
                        button.action()
    screen.fill(dark_blue)

    #Displaying title of game
    game_font = pygame.font.SysFont("Andale Mono", 50)
    game_text = game_font.render("Praddy's Peculiar Penguins", True, (white))
    game_rect = game_text.get_rect(center = (width//2, 140))
    screen.blit(game_text, game_rect)

    #Draws all the buttons int the array on the screen
    for button in buttons:
        button.draw()

    #Puts penguin image on screen    
    screen.blit(penguin,(width-200,height-200))
    imageSize = (200,200)
    penguin = pygame.transform.scale(penguin,imageSize)
    pygame.display.flip()
    pygame.display.update()

