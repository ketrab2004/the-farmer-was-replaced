import movement
import math

def maxd():
    #return 32
    return max_drones()

def split_vertical(
    func,
    world = get_world_size(),
    drones = maxd()
):
    cx,cy = get_pos_x(), get_pos_y()
    y_size = world // drones
    for i in range(drones):
        y = i * y_size
        def run():
            global cx
            global cy
            global y
            movement.skip_to(0,y, cx,cy)
            global func
            func(world, y + y_size, 0, y)
        if not spawn_drone(run) or i == drones - 1:
            run()

def split_lines(
    func,
    dir = East,
    world = get_world_size(),
    drones = maxd()
):
    pass

# Orthogonal Recursive Bisection
def split_grid(
    func,
    x1 = get_world_size(), y1 = get_world_size(),
    x0 = 0, y0 = 0,
    drones = maxd()
):
    if drones == 1:
        def run():
            global x0
            global y0
            global x1
            global y1
            movement.skip_to(x0,y0)
            global func
            func(x1,y1, x0,y0)
        if not spawn_drone(run):
            run()
    if drones <= 1:
        return
            
    drones_lower = drones // 2
    drones_higher = drones - drones_lower
    
    w = x1 - x0
    h = y1 - y0
    
    if w > h:
        w_lower = (w * drones_lower) // drones
        
        split_grid(func, x0 + w_lower,y1, x0,y0, drones_lower)
        split_grid(func, x1,y1, x0 + w_lower, y0, drones_higher)
    else:
        h_lower = (h * drones_lower) // drones
        
        split_grid(func, x1,y0 + h_lower, x0,y0, drones_lower)
        split_grid(func, x1,y1, x0,y0 + h_lower, drones_higher)

def all_finished():
    return num_drones() == 1

def split_task(task, thread_ticks, main_ticks):
    parallel = 200 + max(thread_ticks, main_ticks)
    sequential = thread_ticks + main_ticks
    if parallel < sequential:
        return (spawn_drone(task), task)
    return (None, task)
    
def force_split_task(task):
    return (spawn_drone(task), task)

def join_split_task(handle):
    handle, task = handle
    if handle == None:
        return task()
    return wait_for(handle)
