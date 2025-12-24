import time
import random
import sys
import os
from termcolor import colored

lyric_delays = [2.0, 2.0, 2.0, 2.0] #delay to time the lyrics
tree_size = 11  #the height of the tree
ornament_speed = 0.5  #seconds between ornament color changes
left_margin = 5  


colors = ['red', 'green', 'yellow', 'blue', 'magenta', 'cyan']

lyrics = [
    "Last Christmas, I gave you my heart",
    "But the very next day, you gave it away (You gave it away)",
    "This year, to save me from tears",
    "I'll give it to someone special (Special)"
]

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def hide_cursor(): #hides the terminal curosr
    sys.stdout.write('\033[?25l')
    sys.stdout.flush()

def show_cursor():
    sys.stdout.write('\033[?25h')
    sys.stdout.flush()

def move_cursor_to(row, col):
    sys.stdout.write(f'\033[{row};{col}H')

def print_tree_frame(n, lyrics_to_show, ornament_colors):    
    tree_start_col = left_margin
    tree_width = 2 * n - 1
    current_row = 1
    lyrics_index = 0
    
    #prints the tree rows
    for i in range(n):
        spaces_before = n - 1 - i
        stars = i + 1
        move_cursor_to(current_row, tree_start_col + spaces_before)

        #prints the * with colors
        for j in range(stars):
            color = ornament_colors[i][j]
            sys.stdout.write(colored("* ", color))
        
        #prints the lyrics next to the tree
        if lyrics_index < lyrics_to_show:
            lyric_col = tree_start_col + tree_width + 5
            move_cursor_to(current_row, lyric_col)
            sys.stdout.write(colored(lyrics[lyrics_index], 'cyan'))
            lyrics_index += 1
        current_row += 1
    
    #Print trunk
    trunk_indent = n - 1
    for i in range(3):
        move_cursor_to(current_row, tree_start_col + trunk_indent)
        sys.stdout.write(colored("|||", "white"))
        
        #Continue printing lyrics based on time 
        if lyrics_index < lyrics_to_show:
            lyric_col = tree_start_col + tree_width + 5
            move_cursor_to(current_row, lyric_col)
            sys.stdout.write(colored(lyrics[lyrics_index], 'cyan'))
            lyrics_index += 1
        current_row += 1

    sys.stdout.flush()

def generate_ornament_colors(n): #generates random colors for the ornaments
    ornament_colors = []
    for i in range(n):
        row_colors = [random.choice(colors) for _ in range(i + 1)]
        ornament_colors.append(row_colors)
    return ornament_colors

def animate_tree(n=tree_size):
    clear_screen()
    hide_cursor()
    
    try:
        lyrics_shown = 0
        start_time = time.time()
        last_ornament_change = start_time
        
        ornament_colors = generate_ornament_colors(n)
        
        while True:
            current_time = time.time()
            elapsed = current_time - start_time
            
            #Checks if it's time to show next lyric
            if lyrics_shown < len(lyrics):
                cumulative_delay = sum(lyric_delays[:lyrics_shown + 1])
                if elapsed >= cumulative_delay:
                    lyrics_shown += 1
            
            #Changes the ornament colors 
            if current_time - last_ornament_change >= ornament_speed:
                ornament_colors = generate_ornament_colors(n)
                last_ornament_change = current_time
            
            print_tree_frame(n, lyrics_shown, ornament_colors)
            time.sleep(0.05)
    
    except KeyboardInterrupt:
        #exits with merry chirstmas message when Ctrl+C is pressed :) Merry Christmas coders! <3
        move_cursor_to(n + 5, 1)
        print("\n" + colored("Merry Christmas Coders! <3", "green", attrs=["bold"]) + "\n")
    finally:
        show_cursor()

if __name__ == "__main__":
    animate_tree()