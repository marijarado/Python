##############################################################################################################################################
# Name: Marija R.
# Date: 13.11.2025
# Desc: Monty Hall game. Player picks one door, host purposely opens a wrong door and then gives the player a chance to change or not.
##############################################################################################################################################

import random

print("You are Jerry. Behind one of these doors is Nibbles and behind the other two doors is Tom. Choose the correct one to not get chased down by Tom.")

# Jerry decides which door he's going to pick.
doors = ["🐁", "🐈", "🐈"]
random.shuffle(doors)
first_choice = random.randint(0, 2)

open_doors = [i for i in range(3) if i != first_choice and doors[i] =="🐈"]
open


# Jerry chooses one door. Mammy Two Shoes opens one of the other doors, which isn't Nibbles.

