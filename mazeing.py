import movement
import walls
import pathfind

def get_cost(size = get_world_size()):
    return size * 2**(num_unlocked(Unlocks.Mazes) - 1)

def max_reuses():
    return 300

def spawn_maze(cost = get_cost(get_world_size())):
    plant(Entities.Bush)
    use_item(Items.Weird_Substance, cost)
    
def reuse_maze(cost = get_cost(get_world_size())):
    use_item(Items.Weird_Substance, cost)

def follow_wall(w, rot = -1):
    dir = 0
    dir_count = len(movement.dirs)
    while get_entity_type() == Entities.Hedge:
        dir += rot
        moved = False
        for i in range(dir_count):
            d = (dir + i * -rot) % dir_count
            cardinal = movement.dirs[d]
            if can_move(cardinal):
                dir = d
                move(cardinal)
                moved = True
                break
        if not moved:
            break
        for val in movement.dirs:
            walls.wset(
                w,
                get_pos_x(), get_pos_y(),
                val,
                can_move(val)
            )

def dfs_follow_wall(w, dx,dy):
    stack = list()
    visited = set()
    x,y = get_pos_x(), get_pos_y()
    dirs = None
    while get_entity_type() == Entities.Hedge:
        visited.add((x,y))
        if dirs == None:
            dirs = list()
            for dir in movement.dirs:
                mv = can_move(dir)
                walls.wset(w, x,y, dir, mv)
                if not mv:
                    continue
                ox,oy = movement.dir_to_offset[dir]
                nx,ny = x+ox, y+oy
                if (nx,ny) in visited:
                    continue
                dirs.append(dir)
            dirs = pathfind.best_dirs(dx,dy, x,y, dirs)
        while len(dirs) <= 0:
            if len(stack) <= 0:
                return
            dir, dirs = stack.pop()
            ox,oy = movement.dir_to_offset[dir]
            x -= ox
            y -= oy
            move(movement.dir_flip[dir])
        dir = dirs.pop()
        move(dir)
        stack.append((dir, dirs))
        ox,oy = movement.dir_to_offset[dir]
        x += ox
        y += oy
        dirs = None
    return w

def default_on_treasure(x,y):
    harvest()

def bfs_follow_wall_parallel(w, on_treasure=default_on_treasure):
    startx = get_pos_x()
    starty = get_pos_y()
    visited = {(startx, starty)}
    def follow(x=get_pos_x(), y=get_pos_y()):
        global visited
        lw = walls.new()
        spawned = list()
        treasures = set()
        while get_entity_type() in [Entities.Hedge, Entities.Treasure]:
            if get_entity_type() == Entities.Treasure:
                treasures.add((x,y))
                on_treasure(x,y)
            dirs = list()
            for dir in movement.dirs:
                can = can_move(dir)
                walls.wset(lw, x,y, dir, not can)
                if not can:
                    continue
                ox,oy = movement.dir_to_offset[dir]
                if (x+ox, y+oy) in visited:
                    continue
                dirs.append(dir)
                
            if len(dirs) <= 0:
                return treasures, lw, spawned
            for dir in dirs:
                ox,oy = movement.dir_to_offset[dir]
                nx,ny = x + ox, y + oy
                visited.add((nx,ny))
            while len(dirs) > 1:
                dir = dirs.pop()
                ox,oy = movement.dir_to_offset[dir]
                nx,ny = x + ox, y + oy
                visited.add((nx,ny))
                def task():
                    global visited
                    move(dir)
                    return follow(nx,ny)
                drone = spawn_drone(task)
                while drone == None and get_entity_type() in [Entities.Hedge, Entities.Treasure]:
                    drone = spawn_drone(task)
                spawned.append(drone)
            dir = dirs.pop()
            ox,oy = movement.dir_to_offset[dir]
            x += ox
            y += oy
            move(dir)
        return treasures, lw, spawned
    
    treasures, lw, spawned = follow(startx, starty)
    walls.wfill_merge(w, lw)
    
    while len(spawned) > 0:
        drone = spawned.pop()
        if drone == None:
            continue
        treasure, lw, local_spawned = wait_for(drone)
        for pos in treasure:
            treasures.add(pos)
        walls.wfill_merge(w, lw)
        for local_drone in local_spawned:
            spawned.append(local_drone)
    
    return treasures
