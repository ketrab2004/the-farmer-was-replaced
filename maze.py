import walls

max_relocations = 300
maze_size = get_world_size()

cost = maze_size * 2**(num_unlocked(Unlocks.Mazes) - 1)

substance_count = num_items(Items.Weird_Substance)

clear()
change_hat(Hats.Gold_Hat)

import movement
import pathfind
relocations = 0

wa = walls.new()
def wall_can_move(x, y, dir):
    global maze_size
    if not pathfind.move_is_in_bounds(x,y, dir, maze_size, maze_size):
        return False
    
    global wa
    return not walls.wget(wa, x, y, dir)

x,y = get_pos_x(), get_pos_y()
def update_path(nx,ny):
    global x
    global y
    x = nx
    y = ny
    global walls
    for dir in movement.dirs:
        walls.wset(wa, x,y, dir, not can_move(dir))

plant(Entities.Bush)
use_item(Items.Weird_Substance, cost)

while get_entity_type() == Entities.Hedge:
    dx,dy = measure()
    while x != dx or dy != y:
        x,y = get_pos_x(), get_pos_y()
        update_path(x,y)
        success, path = pathfind.astar(dx,dy, x,y, wall_can_move)
        if not success:
            do_a_flip()
            print("can't find path to", dx, dy)
        success = movement.follow_path(update_path, path)
    if not (substance_count > cost) or relocations >= max_relocations:
        harvest()
        relocations = 0
        walls = dict()
    else:
        use_item(Items.Weird_Substance, cost)
        substance_count -= cost
        relocations += 1
       