from wizardlib import *
from random import randint
name = input("Oh No! Santa lost his present! Quick! Collect the present without being hit by the goblins! W = up A = left S = down D = right")

def add_enemy(x, y, z):
    enemy = add_image("images/enemies/ogre.png", 100)
    check_collision(santa, enemy, subhealth)
    position_element(enemy, x, y)
    distancey = 400
    distancex = 900
    time = 1.5
    
    
    if z is True:
        animate_down(enemy, distancey, time, True)
    if z is False:
        animate_left(enemy, distancex, time, True)
    
def move(pressed_key):
    if pressed_key == "w":
        move_up(santa, 10)
    if pressed_key == "a":
        move_left(santa, 10)
    if pressed_key == "s":
        move_down(santa, 10)
    if pressed_key == "d":
        move_right(santa, 10)
def subhealth():
    global health
    health = health - 1
    position_element(santa, start_x, start_y)
    
    
    def update_hearts():
        update_text(Hearts, "❤️" * health)
    
    
    
    def endgame():
        if health <= 0:
            clear()
            death = add_text("You Lose!", 300)
            position_element(death, "center", "center")
            
        else:
            update_hearts()
    endgame()
def add_present(x, y):
    present = add_image("images/powerups/present-removebg-preview.png", 100)
    position_element(present, x, y)
    check_collision(santa, present, win)
def win():
    clear()
    wins = add_text("You Win!", 300)
    position_element(wins, "center", "center")


start_x = 25
start_y = 25
health = 2

add_background("images/wizards/factory.png")
santa = add_image("images/wizards/santa-removebg-preview.png", 100)
position_element(santa, start_x, start_y)
Hearts = add_text("❤️" * health,70)

add_present(1400,900)
add_enemy("center", "center", True)
add_enemy(200, "center", True)
add_enemy(1600, "center", True)
add_enemy("center", 300, False)
add_enemy("center", 700, False)



fast_keydown(move)
bound_element(santa)
