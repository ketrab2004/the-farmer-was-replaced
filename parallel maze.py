maze_size = get_world_size()

cost = maze_size * 2**(num_unlocked(Unlocks.Mazes) - 1)

substance_count = num_items(Items.Weird_Substance)

clear()
change_hat(Hats.Gold_Hat)

visited = set()
def follow_path(x = get_pos_x(), y = get_pos_y(), fr = None):
    global visited
    while get_entity_type() == Entities.Hedge:
        visited.add((x,y))
        paths = list()
        for dir in movement.dirs:
            ox,oy = movement.dir_to_offset[dir]
            if (x + ox, y + oy) in visited:
                continue
            if can_move(dir):
                paths.append(dir)
    
        if len(paths) <= 0:
            return
        elif len(paths) > 1:
            for i in range(len(paths) - 1):
                dir = paths[i]
                ox,oy = movement.dir_to_offset[dir]
                nx,ny = x + ox, y + oy
                visited.add((nx,ny))
                def task():
                    move(dir)
                    follow_path(nx,ny, movement.dir_flip[dir])
                while spawn_drone(task) == None and get_entity_type() == Entities.Hedge:
                    pass
        dir = paths[len(paths) - 1]
        ox,oy = movement.dir_to_offset[dir]
        x += ox
        y += oy
        move(dir)
        
    if get_entity_type() == Entities.Treasure:
        harvest()

import movement
while True:
    plant(Entities.Bush)
    while num_drones() > 1:
        pass
    use_item(Items.Weird_Substance, cost)
    
    visited = set()
    follow_path()
            