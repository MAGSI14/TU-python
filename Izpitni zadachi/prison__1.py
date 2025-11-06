import random

def create_prison(grid_size, num_guards):
    prison = [['.' for _ in range(grid_size)] for _ in range(grid_size)]
    
    # Place the exit
    exit_x, exit_y = grid_size - 1, random.randint(0, grid_size - 1)
    prison[exit_x][exit_y] = 'E'
    
    # Place the player
    player_x, player_y = 0, 0
    prison[player_x][player_y] = 'P'
    
    # Place guards
    guard_positions = []
    for _ in range(num_guards):
        while True:
            guard_x, guard_y = random.randint(0, grid_size-1), random.randint(0, grid_size-1)
            if prison[guard_x][guard_y] == '.':
                prison[guard_x][guard_y] = 'G'
                guard_positions.append((guard_x, guard_y))
                break
    
    return prison, (player_x, player_y), (exit_x, exit_y), guard_positions

def display_prison(prison):
    for row in prison:
        print(" ".join(row))
    print()

def move_player(prison, player_pos, direction):
    x, y = player_pos
    new_x, new_y = x, y
    
    if direction == 'w' and x > 0:
        new_x -= 1
    elif direction == 's' and x < len(prison) - 1:
        new_x += 1
    elif direction == 'a' and y > 0:
        new_y -= 1
    elif direction == 'd' and y < len(prison[0]) - 1:
        new_y += 1
    
    if prison[new_x][new_y] == 'G':
        print("Caught by a guard! Game Over.")
        return None
    
    prison[x][y] = '.'
    prison[new_x][new_y] = 'P'
    
    return (new_x, new_y)

def play_game(grid_size=5, num_guards=3):
    prison, player_pos, exit_pos, guard_positions = create_prison(grid_size, num_guards)
    
    print("Welcome to Prison Escape! Find the exit without getting caught.")
    
    while True:
        display_prison(prison)
        move = input("Move (WASD): ").lower()
        
        if move not in ['w', 'a', 's', 'd']:
            print("Invalid move. Use W, A, S, or D.")
            continue
        
        new_pos = move_player(prison, player_pos, move)
        
        if new_pos is None:
            break
        
        player_pos = new_pos
        
        if player_pos == exit_pos:
            print("You escaped! Congratulations!")
            break

if __name__ == "__main__":
    play_game()
