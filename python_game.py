
import pygame
import random

pygame.init()

# screen specs
screen_width = 800
screen_heigt = 800
myScreen= pygame.display.set_mode((screen_width, screen_heigt))
pygame.display.set_caption('High Noon')
help_menu = False

# game over screen specs
width = 1200
height = 750
game_over_background = pygame.image.load('images/background.jpg')
game_over_background = pygame.transform.scale(game_over_background, (width, height))
# set the position of the restart button
resTopLeftX = 170
resTopLeftY = 500
buttonWidth = 280
buttonHeight = 120
quitTopLeftX = 750
quitTopLeftY = 500
setup_game_over = False

# background
game_background = pygame.image.load("images/saloon_background.jpeg")
game_background = pygame.transform.scale(game_background , (screen_heigt , screen_width))
background = pygame.image.load("images/Start_menu.png")
background = pygame.transform.scale(background , (screen_heigt , screen_width))
myScreen.blit(background , (0,0))
pygame.display.flip()

# set initial  stats
radius = 15
fps = 30
was_clicked = False
game_over = False
game_start = False
score = 0
time = 0
blink_time = 0

# enemy
enemy_present = True
enemy_attack_base = 150
enemy_attack = enemy_attack_base
enemy_size = 20
enemy_kills = 0
blue_enemy = pygame.image.load('images/Cappello_messicano_blu_2.png')
red_enemy = pygame.image.load('images/Cappello_messicano_rosso_2.png')
green_enemy = pygame.image.load('images/Cappello_messicano_verde2.png')
enemy_type = ['red','blue','green']
selected_enemy = red_enemy

# player
player_down = pygame.image.load('images/main_character_down.png')
player_down = pygame.transform.scale(player_down , (80,80))
player_up = pygame.image.load('images/main_character_up.png')
player_up = pygame.transform.scale(player_up , (80,80))
player_left = pygame.image.load('images/main_character_left.png')
player_left = pygame.transform.scale(player_left , (80,80))
player_right = pygame.image.load('images/main_character_right.png')
player_right = pygame.transform.scale(player_right , (80,80))
player_width = 50
player_height = 50
player_speed = 10
player_start_x = screen_width/2 - player_width/2
player_start_y = screen_heigt/2 - player_height/2
last_direction_moved = 'down'

# bullet
ammo = 6
reload = False
reload_timer = 60
bullet_fired = False
bullet_line_thickness = 4
bullet_color = (142 , 142 , 142)

# reload bar
bar_height = 15
bar_width = 50
barX = player_start_x + player_width // 2 - bar_width // 2
barY = player_start_y + bar_height

# text
fontSize = 70 # change font size
font = pygame.font.Font('images/Amigo.ttf', fontSize)
font_ = pygame.font.Font(None, 45)
titleSize = 90
titleFont = pygame.font.Font('images/Amigo.ttf', titleSize)
fontColor = pygame.Color('white') 
fontColor_2 = pygame.Color('red')

# traps
trap_size = 30
xPos_trap = random.randint(radius, screen_width-radius)
yPos_trap = trap_size*4
endYPos_trap = screen_heigt + trap_size
traps_timer = 90
traps_present = False
traps_active = False
trap_image = pygame.image.load('images/Rotolacampo.png')
trap_image = pygame.transform.scale(trap_image , (trap_size*4 , trap_size*4))



def position_circle():
    xPos_ = random.randint(0, screen_width - enemy_size)
    yPos_ = random.randint(70 ,screen_heigt - enemy_size)
    return xPos_ , yPos_

# draw the first circle
xPos , yPos = position_circle()

# enemy charging bar
enemy_bar_height = 15
enemy_bar_width = 50
enemy_barX = xPos  - bar_width // 2
enemy_barY = yPos - enemy_bar_height - enemy_size
enemy_fill_w = int(enemy_bar_width * (1 - enemy_attack / enemy_attack_base))


# draw the player
player_x = player_start_x
player_y = player_start_y


# function for confronting the facing and playere position and target position
def facing(x_target , y_target ):
    if last_direction_moved == 'down' and y_target >= player_y:
        return True
    elif last_direction_moved == 'up' and y_target <= player_y:
        return True
    elif last_direction_moved == 'right' and x_target >= player_x:
        return True
    elif last_direction_moved == 'left' and x_target <= player_x:
        return True
    else:
        return False



# main loop
while True:
    # start menu
    while True:
        for event in pygame.event.get():

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_s:
                    game_start = True

                if event.key == pygame.K_h:
                    while help_menu is False:

                        for event in pygame.event.get():
                            if event.type == pygame.QUIT:
                                pygame.quit()
                            if event.type == pygame.KEYDOWN:
                                if event.key == pygame.K_s:
                                    help_menu = True
                                    game_start = True
                        lines = ['Use "W A S D" to move around', 'Use left mouse to shoot',
                                 'You only shoot in the direction you are facing', 'Beware of bushes',
                                 'Press S to start']
                        labels = []
                        for line in lines:
                            labels.append(font_.render(line, True, fontColor))

                        myScreen.fill((0, 0, 0))
                        for i, label in enumerate(labels):
                            myScreen.blit(label, ((screen_width - label.get_width()) / 2,
                                                  (screen_heigt - font_.get_height()) / 2 + i * (
                                                              font_.get_height() + 5)))
                        pygame.display.flip()
            if event.type == pygame.QUIT:
                pygame.quit()
            
        if 0 <= blink_time % 100 <= 15 or 31 <= blink_time % 100 <= 45 or 61 <= blink_time % 100 <= 75 :
            myScreen.blit(background , (0,0))
        else:
            lines = ["Press S to enter", "Press H for help"]
            labels = []
            for line in lines:
                labels.append(font.render(line, True, fontColor))

            total_height = len(labels) * (font.get_height() + 5)
            max_width = max(label.get_width() for label in labels)

            pygame.draw.rect(myScreen, (0, 0, 0), [170, 350, max_width, total_height])

            for i, label in enumerate(labels):
                myScreen.blit(label, (170, 350 + i * (font.get_height() + 5)))

        pygame.time.Clock().tick(fps)

        blink_time += 1

        pygame.display.flip()

        # game phase
        while game_over is False and game_start is True:


            for event in pygame.event.get():

                if event.type == pygame.QUIT: # quit button has been pressed
                    pygame.quit()

                if event.type == pygame.MOUSEBUTTONDOWN and reload == False: # if clicked

                    # get mouse position
                    pos= pygame.mouse.get_pos()
                    mouse_xPos = pos[0]
                    mouse_yPos = pos[1]

                    # register bullet line
                    bullet_fired = True
                    start_bullet = (player_x + player_width/2 , player_y + player_height/2)
                    end_bullet = (mouse_xPos , mouse_yPos)


                    # check if hit was sucessfull
                    if facing(xPos, yPos) == True:
                        if xPos - radius <= mouse_xPos <= xPos + radius and yPos - radius <= mouse_yPos <= yPos + radius :
                            score += enemy_attack 
                            enemy_kills += 1   
                            was_clicked = True
                            enemy_attack = enemy_attack_base
                            if enemy_attack_base > 30:
                                enemy_attack_base -= 5
                            if enemy_size >= 10 and time >= 600:
                                enemy_size -= 1 
                            
                        else:
                            ammo -= 1
                            if ammo <= 0:
                                reload = True
                    
                # player movment 
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_d and player_x + player_width < screen_width:
                        player_x += player_speed
                        last_direction_moved = 'right'
                    if event.key == pygame.K_a and player_x > 0:
                        player_x -= player_speed
                        last_direction_moved = 'left'
                    if event.key == pygame.K_w and player_y > 0 :
                        player_y -= player_speed
                        last_direction_moved = 'up'
                    if event.key == pygame.K_s and player_y + player_height < screen_heigt:
                        player_y += player_speed
                        last_direction_moved = 'down'

            # timers section
            time += 1

            # enemy timer
            if enemy_present == True:
                enemy_attack -= 1
                enemy_fill_w = int(bar_width * (1 - enemy_attack / enemy_attack_base))
                if enemy_attack <= 0:
                    game_over = True


            # timer to reload
            if reload == True:
                reload_timer -= 1
                if reload_timer == 0:
                    reload = False
                    reload_timer = 90
                    ammo = 6

            # timer for when to spawn the trap
            if traps_active == False and time % 300 == 0:
                
                xPos_trap = random.randint(trap_size, screen_width - trap_size)
                yPos_trap = trap_size*4
                endXPos_trap = screen_width - xPos_trap + random.randint(-150,150)
                endYPos_trap = screen_heigt + trap_size
                movementX_trap = (xPos_trap - endXPos_trap)/fps
                movementY_trap = (yPos_trap + endYPos_trap)/fps
                traps_timer = 60
                print('trap spawn')
                traps_active = True
            # timer for when to move the trap
            if traps_active == True and traps_present == False:
                traps_timer -= 1
                if traps_timer == 0:
                    traps_present = True
                    print('trap move')

            # collision detection
            if  xPos_trap - trap_size <= player_x  + player_width <= xPos_trap + trap_size and yPos_trap - trap_size <= player_y + player_height <= yPos_trap + trap_size:
                game_over = True

            # draw components
            myScreen.blit(game_background , (0,0))
            if bullet_fired == True: 
                if facing(end_bullet[0], end_bullet[1]):
                    pygame.draw.line(myScreen , bullet_color , start_bullet , end_bullet , bullet_line_thickness)
                bullet_fired = False
            if was_clicked == True:
                xPos , yPos = position_circle()
                enemy_barX = xPos  - bar_width // 2
                enemy_barY = yPos - enemy_bar_height - enemy_size
                selected_enemy_ = random.randint(0,2)
                if enemy_type[selected_enemy_] == 'red':
                    red_enemy = pygame.transform.scale(red_enemy , (enemy_size*8,enemy_size*8))
                    selected_enemy = red_enemy
                elif enemy_type[selected_enemy_] == 'blue':
                    blue_enemy = pygame.transform.scale(blue_enemy , (enemy_size*8,enemy_size*8))
                    selected_enemy = blue_enemy 
                else:
                    green_enemy = pygame.transform.scale(green_enemy , (enemy_size*8,enemy_size*8))
                    selected_enemy = green_enemy
                pygame.draw.circle(myScreen, pygame.Color('red'),(xPos, yPos), enemy_size*2)  # draw circle 
                myScreen.blit(selected_enemy , (xPos - enemy_size*4 , yPos - enemy_size*4))  
                was_clicked = False   
            else:
                pygame.draw.circle(myScreen, pygame.Color('red'),(xPos, yPos), enemy_size*2)
                myScreen.blit(selected_enemy , (xPos - enemy_size*4 , yPos - enemy_size*4))
                pygame.draw.rect(myScreen, (50, 50, 50), [enemy_barX, enemy_barY, enemy_bar_width, enemy_bar_height])
                if enemy_fill_w > 0:
                    pygame.draw.rect(myScreen, (220, 180, 0), [enemy_barX, enemy_barY, enemy_fill_w, enemy_bar_height])
            
            display_time_text = font.render("Time: " + str(round(time/30)) , True , fontColor)
            myScreen.blit(display_time_text , (0,0))
            display_ammo_text = font.render('Ammo: '+str(ammo) , True ,fontColor)
            myScreen.blit(display_ammo_text , (screen_width - display_ammo_text.get_width() , 0))

            
            if traps_active == True and traps_present == False:
                #pygame.draw.circle(myScreen, pygame.Color('yellow'),(xPos_trap, yPos_trap), trap_size*2)
                myScreen.blit(trap_image , (xPos_trap - trap_size*2 , yPos_trap - trap_size*2))

            if traps_active == True and traps_present == True:
                xPos_trap -= movementX_trap
                yPos_trap += movementY_trap
                #pygame.draw.circle(myScreen, pygame.Color('yellow'),(xPos_trap, yPos_trap), trap_size*2)
                myScreen.blit(trap_image , (xPos_trap - trap_size*2 , yPos_trap - trap_size*2))
                if yPos_trap >= endYPos_trap:
                    traps_active = False
                    traps_present = False



            if reload == True:
                barX = player_x + player_width // 2 - bar_width // 2
                barY = player_y - bar_height - 5
                pygame.draw.rect(myScreen, (50, 50, 50), [barX, barY, bar_width, bar_height])
                fill_w = int(bar_width * (1 - reload_timer / 90))
                if fill_w > 0:
                    pygame.draw.rect(myScreen, (220, 180, 0), [barX, barY, fill_w, bar_height])


            # draw player
            #pygame.draw.rect(myScreen , pygame.Color('cyan'),[player_x , player_y, player_width, player_height])
            if last_direction_moved == 'up':
                myScreen.blit(player_up , (player_x , player_y))
            elif last_direction_moved == 'down':
                myScreen.blit(player_down , (player_x , player_y))
            elif last_direction_moved == 'left':
                myScreen.blit(player_left , (player_x , player_y))
            else:
                myScreen.blit(player_right , (player_x , player_y))

            # show the frame 
            pygame.display.flip()
            pygame.time.Clock().tick(fps) 


        # result screen
        while game_start is True and game_over is True:
            if setup_game_over == False:
                myScreen = pygame.display.set_mode((width, height))
                myScreen.blit(game_over_background, (0, 0))
                shadow = titleFont.render("Game Over", True, (80, 0, 0))
                myScreen.blit(shadow, (width//2 - shadow.get_width()//2 + 3, 133))
                gameOver = titleFont.render("Game Over", True, (200, 50, 30))
                myScreen.blit(gameOver, (width//2 - gameOver.get_width()//2, 130))

                shadow = titleFont.render("Score: "+ str(time + score), True, (80, 0, 0))
                myScreen.blit(shadow, (width//2 - shadow.get_width()//2 + 38, 303))
                scoreText = titleFont.render("Score: "+ str(time + score), True, (230, 180, 80))
                myScreen.blit(scoreText, (width//2 - scoreText.get_width() // 2+35, 300))

                restartRect = pygame.draw.rect(myScreen, (139, 30, 20), [resTopLeftX, resTopLeftY, buttonWidth, buttonHeight], border_radius=20)
                restartText = font.render("Restart", True, (240, 200, 100))
                myScreen.blit(restartText, (resTopLeftX + buttonWidth // 2 - restartText.get_width() // 2, resTopLeftY + buttonHeight // 2 - restartText.get_height() // 2 + 5))

                quitRect = pygame.draw.rect(myScreen, (139, 30, 20), [quitTopLeftX, quitTopLeftY, buttonWidth, buttonHeight], border_radius=20)
                quitText = font.render("Quit", True, (240, 200, 100))
                myScreen.blit(quitText, (quitTopLeftX + buttonWidth//2 - quitText.get_width()//2, quitTopLeftY + buttonHeight//2 - quitText.get_height() // 2 + 5))


                setup_game_over = True
            # close the window incase the user quits
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    # gets the position of the mouse
                    pos = pygame.mouse.get_pos()
                    mouse_x = pos[0]
                    mouse_y = pos[1]
                    #checks if the mouse clicked inside one of the boxes
                    if mouse_x >= resTopLeftX and mouse_x <= resTopLeftX + buttonWidth and mouse_y >= resTopLeftY and mouse_y <= resTopLeftY + buttonHeight:
                        setup_game_over = False
                        myScreen = pygame.display.set_mode((screen_width,screen_heigt))
                        ammo = 6
                        time = 0
                        player_x = player_start_x
                        player_y = player_start_y
                        enemy_attack_base = 150
                        enemy_attack = enemy_attack_base
                        enemy_size = 20
                        score = 0
                        enemy_kills = 0

                        game_over = False
                    if mouse_x >= quitTopLeftX and mouse_x <= quitTopLeftX + buttonWidth and mouse_y >= quitTopLeftY and mouse_y <= quitTopLeftY + buttonHeight:
                        pygame.quit()
                        

            pygame.display.flip()


# myText_game_over = font.render("Score: \n Time: " + str(time) +"\n Enemy kills: "+str(enemy_kills) + '\n Swiftness bonus: '+ str(score) + '\n Total: '+ str(time + score), True, fontColor)
     
