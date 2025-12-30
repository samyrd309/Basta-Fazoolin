from menus_items import *
from classes import Menu


'''
Note: The time is in military format
'''
# Menu Instances

# Brunch menu
brunch = Menu("Brunch", brunch_items, 1100, 1600)

# Early Bird menu 
early_bird = Menu ("Early-bird", early_bird_items, 1500, 1800)

# Dinner menu
dinner = Menu("Dinner", dinner_items, 1700, 2300)

# Kids menu
kids = Menu("Kids", kids_items, 1100, 2100)

# Arepas menu
arepas_menu = Menu("Take a’ Arepa", take_a_arepa_items, 1000, 2000)