#importing necessary modules
import pygame as pg
import sys
import math
from math import pi, cos, sin, sqrt
import random
import numpy as np

#initialises imported modules
pg.init()

#Assigning variables
score = 0
state = 0
user_input_velocity = ''
user_input_angle = ''
user_name_input = ''
first = False
valid_angle_input = False
valid_vel_input = False

#Asssigning colour variables
light_blue = (179, 207, 230)
dark_blue = (30, 18, 102)
snow_colour = (147, 186, 237)
purple = (255,0,255)
white = (255,255,255)

#Assigning fonts and size
base_font = pg.font.Font(None,32)
menu_font = pg.font.Font(None, 35)

#Function to display text on screen
def display(text, colour, position):
    font = pg.font.Font(None, 30)
    render_text = font.render(text, True, colour)
    screen.blit(render_text, position)
#Class to create buttons
class Button:
    #Create with name, co-ordinate it is displayed at, and function it carries out when pressed
    def __init__(self, button_name, x, y, action):
        #All buttons drawn to the same dimensions
        self.rect = pg.rect.Rect(x, y, 200, 50)
        self.button_name = button_name
        self.action = action
    #Draws the button onto the screen as a rectangle with text
    def draw(self):
        menu_font = pg.font.Font(None, 35)
        pg.draw.rect(screen, (dark_blue), self.rect)
        pg.draw.rect(screen, (dark_blue), self.rect, 2)
        text_surface = menu_font.render(self.button_name, True, (white))
        text_rect = text_surface.get_rect(center = self.rect.center)
        screen.blit(text_surface, text_rect)

#Draws a solid coloured rectangle on screen, size and colour passed through
class rectangle():
    def __init__(self, size, colour):
        self.surface = pg.Surface(size)
        self.surface.fill(colour)
        
    def show(self, position):
        rect = self.surface.get_rect(topleft = position)
        screen.blit(self.surface, rect)

#State changes after a launch is completed
def changeState():
    global state 
    state += 1
    print(state)

#Ensures user input for angle is a valid integer between 0-90   
def validate_angle(angle):
    try:
        angle = int(angle)
    except ValueError:
        return False
    if 0<=angle<91:
        return True
    else:
        return False
    
#Ensures user input for velocity is a valid integer between 0-1000     
def validate_velocity(velocity):
    try:
        velocity = int(velocity)
    except ValueError:
        return False
    if 0<=velocity<=1000:
        return True
    else:
        return False

    
def check_score():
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

    def insert_score(score, name, leaderboard):
        score_inserted = False

        #If the name is already in the leaderboard, it will keep the entry with the higher score
        for i, (existing_score, existing_name) in enumerate (leaderboard):
            if name == existing_name:
                if existing_score < score:
                    leaderboard[i] = (score, name)
                return leaderboard
            
        #Will insert new score in correct place within already ordered descending list
        for i, (existing_score, _) in enumerate (leaderboard):
            
            if score > existing_score:
                leaderboard.insert(i,(score, name))
                score_inserted = True
                break
        if not score_inserted:
            leaderboard.append((score, name))

        
        leaderboard = leaderboard[:5]
        return leaderboard
    
    #saves the new leaderboard
    def save_leaderboard():
        with open("leaderboard.txt", "w") as f:
            for score, name in leaderboard:
                f.write(f'{score},{name}\n')
    
    leaderboard = insert_score(score, user_name_input, leaderboard)
    save_leaderboard()

#Function that runs when reset button is pressed, takes back to main menu
def reset_game():
    global score, state, user_input_velocity, user_input_angle, user_name_input
    global first, trajectory_path, trajectory_path2, trajectory_path3
    global complete_state_1, complete_state_2, complete_state_3
    global snowball_pos, initial_velocity, launch_angle
    global random_x, random_y

    # Resetting game variables to their initial values, previous data from paths/score is erased.
    score = 0
    state = 0
    user_input_velocity = ''
    user_input_angle = ''
    user_name_input = ''
    first = False
    trajectory_path = [(5, 450)]
    trajectory_path2 = []
    trajectory_path3 = []
    complete_state_1 = False
    complete_state_2 = False
    complete_state_3 = False
    snowball_pos = (5, 450)
    initial_velocity = 0  
    launch_angle = 0      
    random_x = random.randint(150, 900)  
    random_y = random.randint(115, 425)  


def main():
    #initialises screen of a certain size
    global screen
    screen = pg.display.set_mode((1000,600))
    clock = pg.time.Clock()

    global user_input_velocity
    user_input_velocity_box = pg.Rect(210,30,100,30)

    global user_input_angle
    user_input_angle_box = pg.Rect(210,70,100,30)

    global user_name_input
    user_name = pg.Rect(540,275,300,30)

    first = False


    # setting our variables
    ice_ground = rectangle((1000,100),(snow_colour)) 
    snowball_pos = (5,450)
    gravity = 98
    menu_font = pg.font.Font(None, 35)
    time_counter = 120
    trajectory_path = [(5,450)]
    trajectory_path2 = []
    trajectory_path3 = []
    global state
    time_interval = 0.1
    running = True
    base_font = pg.font.Font(None,32)

    initial_velocity = 0
    launch_angle = 0
    global score

    col_click = pg.Color("purple")
    col_unclicked = pg.Color("lightskyblue3")
    col2 = col_unclicked
    col = col_unclicked
    
    activatedVel = False
    activatedAngle = False
    activated_name = False


    complete_state_1 = False
    complete_state_2 = False
    complete_state_3 = False

    vx = initial_velocity *cos(launch_angle*pi/180)
    vy = initial_velocity *sin(launch_angle*pi/180)
    
    penguin = pg.image.load("assets/pictures/blackpenguin.png").convert()
    
    random_y = random.randint(150,450)
    random_x = random.randint(150,900)

    def get_user_name():
        game_font1 = pg.font.SysFont("Andale Mono", 30)
        thank_you_message = game_font1.render("THANK YOU FOR PLAYING!!!", 1, (white))
        user_name_message = base_font.render("Enter username: ", 1, (white))
        screen.blit(user_name_message, (user_name.x - 200, user_name.y + 5))
        screen.blit(thank_you_message, (290, 200 ))
        pg.draw.rect(screen, col3, user_name, 2)

        text = base_font.render(user_name_input, True, (255,0,255))
        screen.blit(text, ((user_name.x + 5, user_name.y + 5)))

        user_name.w = max(text.get_width()+10, 100)

    #Main loop
    while running == True:
        fps = clock.get_fps()
        if fps >= 60:
            fps = 60
        if fps == 0:
            fps = 10**100
        events = pg.event.get()
        for event in events:

            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()

            #Detects if different buttons are clicked on
            if event.type == pg.MOUSEBUTTONDOWN:
                if user_input_velocity_box.collidepoint(event.pos):
                    activatedVel = True
                else:
                    activatedVel = False
                if user_input_angle_box.collidepoint(event.pos):
                    activatedAngle = True
                else:
                    activatedAngle = False

                if user_name.collidepoint(event.pos):
                    activated_name = True
                else:
                    activated_name = False

                if reset_button.rect.collidepoint(event.pos):
                    reset_game()
                    return
                    
                
                if launch_button.rect.collidepoint(event.pos):
                    if validate_angle(user_input_angle) == True and validate_velocity(user_input_velocity) == True:
                        launch_button.action()
                    else:
                        wrong_input_message = base_font.render("Please enter a valid velocity or angle", 1, (white))
                        screen.blit(wrong_input_message, (300, 200 ))
                        
                        pg.display.update()
                        pg.time.delay(4000)
                        

            if event.type == pg.KEYDOWN:

                if activatedVel == True:

                    if event.key == pg.K_BACKSPACE:
                        user_input_velocity = user_input_velocity[:-1]
                    else:
                        user_input_velocity += event.unicode

                if activatedAngle == True:

                    if event.key == pg.K_BACKSPACE:
                        user_input_angle = user_input_angle[:-1]
                    else:
                        user_input_angle += event.unicode

                if activated_name == True:

                    if event.key == pg.K_BACKSPACE:
                        user_name_input = user_name_input[:-1]

                    elif event.key == pg.K_RETURN:
                        check_score()

                    else:
                        user_name_input += event.unicode

        #screen is filled black
        screen.fill((0,0,0))

        #If these boxes are clicked on, the outline colour of the box will change.
        if activatedVel == True:
            col = col_click
        else:
            col = col_unclicked

        if activatedAngle == True:
            col2 = col_click
        else:
            col2 = col_unclicked

        if activated_name == True:
            col3 = (255,0,255)
        else:
            col3 = (light_blue)

        #Penguin image generated at a random co ordinate on screen
        screen.blit(penguin,(random_x,random_y))
        imageSize = (75,75)
        penguin = pg.transform.scale(penguin,imageSize)
    
        #boxes for user inputs are drawn
        pg.draw.rect(screen, col, user_input_velocity_box, 2)
        pg.draw.rect(screen, col2, user_input_angle_box, 2)


        text = base_font.render(user_input_velocity, True, (white))
        screen.blit(text, ((user_input_velocity_box.x + 5, user_input_velocity_box.y + 5)))

        user_input_velocity_box.w = max(text.get_width()+10, 100)

        text = base_font.render(user_input_angle, True, (white))
        screen.blit(text, ((user_input_angle_box.x + 5, user_input_angle_box.y + 5)))

        user_input_angle_box.w = max(text.get_width()+10, 100)
        
        #white rectangle at bottom of screen is drawn for ground
        ice_ground.show((0,500)) 
        #white circle (snowball drawn on screen)
        pg.draw.circle(screen,(white), snowball_pos, 10)       

        #Will draw a trajectory path line in three different colours for each launch
        #Launch 1 - pink line
        try:
            pg.draw.lines(screen,(255,0,255), False, trajectory_path, 5)

        except:
            pass

        #Launch 2 - blue line
        try:
            pg.draw.lines(screen,(38, 65, 201), False, trajectory_path2, 5)

        except:
            pass

        #Launch 3 - purple line
        try:
            pg.draw.lines(screen,(87, 5, 168), False, trajectory_path3, 5)

        except: 
            pass
  

        #calculates angular velocity using resolved components
        angular_velocity = sqrt(vx**2+vy**2)
        
        #First time launch button is pressed
        if state == 1 and complete_state_1 == False:
            
            if first == False:
                initial_velocity = int(user_input_velocity)
                launch_angle = int(user_input_angle)
                #calculates horizontal and vertical components of velocity
                vx = initial_velocity *cos(launch_angle*pi/180)
                vy = initial_velocity *sin(launch_angle*pi/180)
                # print("vertical velocity component is: ", vy)
                # print("horizontal velocity component is: ", vx)
                #calculates angular velocity using resolved components
                angular_velocity = sqrt(vx**2+vy**2)
                first = True
            
            if time_counter >= fps:
                time_counter = 0
                #appends current co ordinates of snowball to trajectory path so line can be drawn
                trajectory_path.append(snowball_pos)
            else:
                time_counter += fps/(60*time_interval)
            
            #if ball slows down to almost 0 velocity, will append last position
            if angular_velocity < 1:
                trajectory_path.append(snowball_pos)
                #Returns snowball back to original position
                snowball_pos = (5,450)
                complete_state_1 = True
                

                #Converts list to array
                trajectory_path = np.array(trajectory_path)
                #Co-ordinates of centre of penguin image
                target = np.array((random_x+37.5, random_y+37.5))              
                #Calculates the distance from each point on the trajectory path and the target
                distance = np.linalg.norm(trajectory_path-target,axis = 1 )
                #Finds the smallest distance value
                min_value = np.argmin(distance) 
                print(f"closest hit is{trajectory_path[min_value]}, distance of {distance[min_value]}")
                #if distance from target is small, you get 10 points
                if distance[min_value] < 50:
                    print("Points given this round: 10")
                    score = score + 10
                #if distance from target is slightly further away you get less points (5)
                elif distance[min_value] < 100:
                    print("Points given this round: 5")
                    score = score + 5
                #if path not close to target, no points are added
                else:
                    print("Points given this round: 0")
                    score = score
                
                #resetting variables
                #print("Co-ordinates of launch are: ", trajectory_path)
                ###
                vx = initial_velocity *cos(launch_angle*pi/180)
                vy = initial_velocity *sin(launch_angle*pi/180)
                time_counter = 120

                angular_velocity = sqrt(vx**2+vy**2)

                first = False
                #generating penguin in new random location
                random_y = random.randint(150,450)
                random_x = random.randint(150,900)
            
            snowball_pos = (snowball_pos[0]+vx/fps, snowball_pos[1]-vy/fps)
            vy = vy - gravity/fps
 


        elif state == 2 and complete_state_2 == False:
            if first == False:
                initial_velocity = int(user_input_velocity)
                launch_angle = int(user_input_angle)
                vx = initial_velocity *cos(launch_angle*pi/180)
                vy = initial_velocity *sin(launch_angle*pi/180)
                # print("vertical velocity component is: ", vy)
                # print("horizontal velocity component is: ", vx)
                angular_velocity = sqrt(vx**2+vy**2)
                first = True
            
            if time_counter >= fps:
                time_counter = 0
                trajectory_path2.append(snowball_pos)
            else:
                time_counter += fps/(60*time_interval)
            
            if angular_velocity < 1:
                trajectory_path2.append(snowball_pos)
                snowball_pos = (5,450)
                complete_state_2 = True

                trajectory_path2 = np.array(trajectory_path2)
                target = np.array((random_x + 37.5, random_y + 37.5))
                distance = np.linalg.norm(trajectory_path2-target,axis = 1 )
                min_value = np.argmin(distance) 
                print(f"closest hit is{trajectory_path2[min_value]}, distance of {distance[min_value]}")
                if distance[min_value] < 50:
                    score = score + 10

                elif distance[min_value] < 100:
                    score = score + 5

                else:
                    score = score
                
                vx = initial_velocity *cos(launch_angle*pi/180)
                vy = initial_velocity *sin(launch_angle*pi/180)
                time_counter = 120
                angular_velocity = sqrt(vx**2+vy**2)
                first = False
                random_y = random.randint(150,450)
                random_x = random.randint(150,900)
            
            snowball_pos = (snowball_pos[0]+vx/fps, snowball_pos[1]-vy/fps)
            vy = vy - gravity/fps

            

        elif state == 3 and complete_state_3 == False:
            if first == False:
                initial_velocity = int(user_input_velocity)
                launch_angle = int(user_input_angle)
                vx = initial_velocity *cos(launch_angle*pi/180)
                vy = initial_velocity *sin(launch_angle*pi/180)
                # print("vertical velocity component is: ", vy)
                # print("horizontal velocity component is: ", vx)
                angular_velocity = sqrt(vx**2+vy**2)
                first = True
            
           
            if time_counter >= fps:
                time_counter = 0
                trajectory_path3.append(snowball_pos)
            else:
                time_counter += fps/(60*time_interval)
            
            if angular_velocity < 1:
                trajectory_path3.append(snowball_pos)
                snowball_pos = (5,450)
                complete_state_3 = True
                trajectory_path3 = np.array(trajectory_path3)
                target = np.array((random_x + 37.5, random_y + 37.5))
                distance = np.linalg.norm(trajectory_path3-target,axis = 1 )
                min_value = np.argmin(distance) 
                print(f"closest hit is{trajectory_path3[min_value]}, distance of {distance[min_value]}")
                if distance[min_value] < 50:
                    score = score + 10

                elif distance[min_value] < 100:
                    score = score + 5

                else:
                    score = score

                vx = initial_velocity *cos(launch_angle*pi/180)
                vy = initial_velocity *sin(launch_angle*pi/180)
                time_counter = 120

                angular_velocity = sqrt(vx**2+vy**2)
                first = False
                #After the third launch, user is asked to enter their username
                get_user_name()


            snowball_pos = (snowball_pos[0]+vx/fps, snowball_pos[1]-vy/fps)
            vy = vy - gravity/fps    

        #if snowball off screen, resets velocity 
        if snowball_pos[0] > 990:
            snowball_pos= (990,snowball_pos[1])
            vx = 0
            vy = 0


        if snowball_pos[0] < 10:
            snowball_pos= (10,snowball_pos[1])
            
        #if snowball off screen, resets velocity 
        if snowball_pos[1] > 510:
            vx = 0
            vy = 0

        #Draws launch and reset buttons on screen
        launch_button = Button("Launch", 340, 40, changeState)
        launch_button.draw()  
        reset_button = Button("Menu/Reset", 70, 520, None)
        reset_button.draw()

        #Displays what the user is meant to enter in each box
        display(f'Velocity (0-1000) =' , (white), (user_input_velocity_box.x-200, user_input_velocity_box.y+5))
        display(f'Angle (0-90) =' , (white), (user_input_angle_box.x-152, user_input_angle_box.y+5))

        #Displays the current score and number of throws left
        display(f'Throws left: {max(0,3-state)}', (white), (570, user_input_velocity_box.y+5) )
        display(f'Score: {score}', (white), (590,user_input_velocity_box.y+35) )

        #Displays the changing vertical and constant horizontal component of velocity
        display(f'Vertical velocity: {int(vy)}', (white), (758 ,user_input_velocity_box.y+5) )
        display(f'Horizontal velocity: {int(vx)}', (white), (750, user_input_velocity_box.y+35) )

        #Asks the user to enter their username after the third launch has been completed
        if complete_state_3 == True:
            get_user_name()
    
        pg.display.update()
        clock.tick(60)
        