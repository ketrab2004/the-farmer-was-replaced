import mazeing
import movement
import walls
import pathfind

def setup():
    change_hat(Hats.Gold_Hat)

def iterate(
    x1=get_world_size(), y1=get_world_size(),
    x0=0, y0=0,
    max_reuses=mazeing.max_reuses()
):
    w = x1-x0
    h = y1-y0
    m = min(w,h)
    cost = mazeing.get_cost(m)
    
    movement.skip_to(x0 + m//2, y0 + m//2)
    mazeing.spawn_maze(cost)
    w = walls.new()
    def on_treasure(x,y):
        mazeing.reuse_maze(cost)
    treasures = mazeing.bfs_follow_wall_parallel(w, on_treasure)
    if len(treasures) <= 0:
        return # no treasure!
    max_reuses -= len(treasures)
    
    def can_step(x,y, dir):
        if not pathfind.move_is_in_bounds(x,y, dir, x1,y1, x0,y0):
            return False
        return not walls.wget(w, x,y, dir)
        
    def update_walls(x,y):
        global w
        #TODO if wall is different than recorded, find new path
        for dir in movement.dirs:
            walls.wset(w, x,y, dir, not can_move(dir))

    while max_reuses > 0:
        dx,dy = measure()
        
        #TODO reuse previous path backwards partially
        
        pathfinder = pathfind.bfs
        if max_reuses < 250:
            pathfinder = pathfind.dfs
        success, path = pathfinder(dx,dy, can_step)
        if not success:
            quick_print(success, path)
            return
        if not movement.follow_path(update_walls, path):
            quick_print("hit wall...", path)
            for dir in movement.dirs:
                quick_print(dir, walls.wget(w, get_pos_x(), get_pos_y(), dir))
            a = 1/0
            return
        if max_reuses > 1:
            mazeing.reuse_maze(cost)
        else:
            harvest()
        max_reuses -= 1
    
if __name__ == "__main__":
    clear()
    setup()
    iterate()
    #while True:
        #iterate()
