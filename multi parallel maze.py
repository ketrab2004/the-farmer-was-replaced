import movement
import mazeing
import parallel
import walls
import time

def action(x1,y1, x0,y0):
    w = x1-x0
    h = y1-y0
    m = min(w,h)
    max_move = get_world_size() + parallel.maxd()
    ticks = get_tick_count()
    movement.skip_to(x0 + m//2,y0 + m//2)
    ticks = max_move * 200 - (get_tick_count() - ticks)
    time.wait_ticks(ticks)
    rot = -1
    while True:
        movement.skip_to(x0 + m//2,y0 + m//2)
        mazeing.spawn_maze(m)
        #maze2.follow_wall(walls.new(), rot)
        
        measured = measure()
        if str(measured)[0] != "(" or len(measured) != 2:
            return # not in maze
        dx,dy = measured
        
        mazeing.dfs_follow_wall(walls.new(), dx,dy)
        harvest()
        rot *= -1
    
clear()
parallel.split_grid(action)
