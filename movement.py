import math

vertical_move = {-1:South, 1:North}

dirs = [North, East, South, West]
dir_to_offset = {
    North: (0, 1),
    East: (1, 0),
    South: (0, -1),
    West: (-1, 0)
}
offset_to_dir = {
    (0, 1): North,
    (1, 0): East,
    (0, -1): South,
    (-1, 0): West
}
dir_flip = {
    North: South,
    East: West,
    South: North,
    West: East
}
dir_to_i = {
    North: 0,
    East: 1,
    South: 2,
    West: 3
}

def fill_line(
    on_step,
    dir = East,
    x = get_pos_x(), y = get_pos_y(),
    line_len = get_world_size()
):
    dx,dy = dir_to_offset[dir]
    on_step(x,y)
    for i in range(line_len - 1):
        move(dir)
        x += dx
        y += dy
        on_step(x,y)
    dir = dir_flip[dir]
    for i in range(line_len - 1):
        move(dir)
        x -= dx
        y -= dy
        on_step(x,y)

def fill_line_once(
    on_step,
    dir = East,
    x = get_pos_x(), y = get_pos_y(),
    line_len = get_world_size()
):
    dx,dy = dir_to_offset[dir]
    on_step(x,y)
    for i in range(line_len - 1):
        move(dir)
        x += dx
        y += dy
        on_step(x,y)

def fill_uneven(
    on_step,
    x1=get_world_size(), y1=get_world_size(),
    x0=0, y0=0
):
    x,y = x0,y0
    on_step(x,y)
    vert = 1
    for i in range(x0, x1):
        for j in range(y0, y1 - 1):
            y += vert
            move(vertical_move[vert])
            on_step(x,y)
        if i >= x1 - 1:
            break
        vert *= -1
        x += 1
        move(East)
        on_step(x,y)
    skip_to(x0,y0, x,y)
        
def fill(
    on_step,
    x1=get_world_size(), y1=get_world_size(),
    x0=0, y0=0
):
    w,h = x1-x0, y1-y0
    x,y = x0,y0
    if w == 1:
        return fill_line(on_step, North, x0, y0, h)
    elif h == 1:
        return fill_line(on_step, East, x0, y0, w)
    
    dir,dir2 = North, East
    if not math.is_even(w):
        if math.is_even(h):
            dir,dir2 = dir2,dir
            w,h = h,w
        else:
            return fill_uneven(on_step, x1,y1, x0,y0)
    
    dx,dy = dir_to_offset[dir]
    dx2,dy2 = dir_to_offset[dir2]
   
    on_step(x,y)
    
    move(dir)
    x += dx
    y += dy
    for i in range(w):
        for j in range(h-2):
            on_step(x,y)
            move(dir)
            x += dx
            y += dy
        if i >= w - 1:
            break
        dir = dir_flip[dir]
        dx *= -1
        dy *= -1
        on_step(x,y)
        move(dir2)
        x += dx2
        y += dy2
    on_step(x,y)
    move(dir)
    x += dx
    y += dy
    dir2 = dir_flip[dir2]
    for i in range(w-1):
        on_step(x,y)
        move(dir2)
        x -= dx2
        y -= dy2

def fill_full(on_step, world=get_world_size()):
    # 2.47% slower
    for x in range(world):
        for y in range(world):
            on_step(x,y)
            move(North)
        move(East)

def looped_nearest_pos(
    dx,dy,
    x=get_pos_x(), y=get_pos_y(),
    world = get_world_size()
):
    w = abs(dx-x)
    if abs(dx+world - x) < w:
        dx += world
    elif abs(dx-world - x) < w:
        dx -= world
        
    h = abs(dy-y)
    if abs(dy+world - y) < h:
        dy += world
    elif abs(dy-world - y) < h:
        dy -= world
    return dx,dy

def skip_to_unlooped(
    dx,dy,
    x=get_pos_x(), y=get_pos_y()
):
    while x != dx or y != dy:
        if x > dx:
            if not move(West):
                return False
            x = x - 1
        elif x < dx:
            if not move(East):
                return False
            x = x + 1
        
        if y > dy:
            if not move(South):
                return False
            y = y - 1
        elif y < dy:
            if not move(North):
                return False
            y = y + 1
    return True

def skip_to(
    dx,dy,
    x=get_pos_x(), y=get_pos_y(),
    world = get_world_size()
):
    dx,dy = looped_nearest_pos(dx,dy, x,y, world)
    return skip_to_unlooped(dx,dy, x,y)
            
def follow_path(on_step, path = []):
    if len(path) == 0:
        return
    (x,y), dir = path[0]
    
    for (x,y), dir in path:
        if not can_move(dir):
            return False
        success = move(dir)
        if not success:
            return False
        dx,dy = dir_to_offset[dir]
        x += dx
        y += dy
        on_step(x,y)
    return True
