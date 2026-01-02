import sort
import movement

def manhattan_dist(x1,y1, x2,y2):
    return abs(x1 - x2) + abs(y1 - y2)

def best_dirs(dx,dy, x=get_pos_x(),y=get_pos_y(), options = list(movement.dirs)):
    def dist_sort_comp(a, b):
        ax,ay = movement.dir_to_offset[a]
        a = manhattan_dist(x+ax, y+ay, dx,dy)
        bx,by = movement.dir_to_offset[b]
        b = manhattan_dist(x+bx, y+by, dx,dy)
        
        return a > b
        #return abs(ax) + abs(ay) > abs(bx) + abs(by)
    sort.bubble(options, dist_sort_comp)
    return options

def possible_dirs(can_move, visited, x,y):
    dirs = list()
    for dir in movement.dirs:
        ox,oy = movement.dir_to_offset[dir]
        if (x+ox, y+oy) in visited:
            continue
        
        if not can_move(x,y, dir):
            continue
   
        dirs.append(dir)
    return dirs

def move_is_in_bounds(
    x, y, dir,
    ax = get_world_size(), ay = get_world_size(),
    ix = 0, iy = 0
):
    if x <= ix and dir == West:
        return False
    elif x >= ax - 1 and dir == East:
        return False
    elif y <= iy and dir == South:
        return False
    elif y >= ay - 1 and dir == North:
        return False
    return True

def default_can_move(x,y, dir):
    return True

def dfs(dx, dy, can_move=default_can_move, x=get_pos_x(), y=get_pos_y()):
    stack = list()
    visited = {(x,y)}
    
    dirs = best_dirs(dx,dy, x,y, possible_dirs(can_move, visited, x,y))
    
    while x != dx or y != dy:
        while len(dirs) <= 0 and len(stack) > 0:
            (x,y), dir, dirs = stack.pop()
        if len(dirs) <= 0:
            break
        
        dir = dirs.pop()
        stack.append(((x,y), dir, dirs))
        ox,oy = movement.dir_to_offset[dir]
        x += ox
        y += oy
        visited.add((x,y))
        
        dirs = best_dirs(dx,dy, x,y, possible_dirs(can_move, visited, x,y))
        
    path = list()
    for pos, dir, _ in stack:
        path.append((pos, dir))
    return x == dx and y == dy, path

def bfs(dx,dy, can_move=default_can_move, x=get_pos_x(),y=get_pos_y()):
    sx,sy = x,y
    import queue
    q = queue.new([(x,y)])
    visited = {(x,y): None}
    
    nearest = (x,y)
    nearest_dist = 2**32
    while queue.size(q) > 0 and nearest != (dx,dy):
        (x,y) = queue.dequeue(q)
        dist = manhattan_dist(x,y, dx,dy)
        if dist < nearest_dist:
            nearest = (x,y)
            nearest_dist = dist
        
        dirs = possible_dirs(can_move, visited, x,y)
        for dir in dirs:
            ox,oy = movement.dir_to_offset[dir]
            pos = (x+ox, y+oy)
            visited[pos] = dir
            
            if pos == (dx,dy):
                nearest = pos
                nearest_dist = 0
                break
            
            queue.enqueue(q, pos)
            
    path = list()
    x,y = nearest
    while (x,y) != (sx,sy):
        dir = visited[(x,y)]
        ox,oy = movement.dir_to_offset[dir]
        x -= ox
        y -= oy
        path.append(((x,y), dir))
    
    return nearest == (dx,dy), sort.reverse(path)

def default_heuristic(x,y, dx,dy, steps):
    return abs(x - dx) + abs(y - dy) + steps

def astar_heap_comp(a, b):
    return a[0] < b[0]

def astar(
    dx,dy,
    can_move = default_can_move,
    x = get_pos_x(), y = get_pos_y(),
    heuristic = default_heuristic
):
    import heap
    
    stack = heap.new([], astar_heap_comp)
    cx,cy = x,y
    steps = 0
    cdir = None
    
    best = (cx,cy)
    best_score = heuristic(cx,cy, dx,dy, steps)
    visited = {best: (best_score, None)}
    
    while (cx != dx or cy != dy) and (dx,dy) not in visited:
        for dir in movement.dirs:
            if not can_move(cx,cy, dir):
                continue
            ox,oy = movement.dir_to_offset[dir]
            nx = cx + ox
            ny = cy + oy
            score = heuristic(nx,ny, dx,dy, steps)
            if (nx,ny) in visited and score >= visited[(nx,ny)][0]:
                continue
            heap.hpush(stack, (score, steps + 1, (nx,ny), dir))
        next = heap.hpop(stack)
        if next == None:
            break
        score, steps, pos, cdir = next
        better = True
        if pos in visited:
            old_score, _ = visited[pos]
            better = score < old_score
        if better:
            visited[pos] = (score, cdir)
            if score < best_score:
                best_score = score
                best = pos
        (cx,cy) = pos
    
    steps = list()
    success = True
    if (cx,cy) != (dx,dy):
        cx,cy = best
        success = False
    dir = None
    while cx != x or cy != y:
        score, dir2 = visited[(cx,cy)]
        ox,oy = movement.dir_to_offset[dir2]
        cx -= ox
        cy -= oy
        dir = dir2
        steps.append(((cx,cy), dir))

    return success, sort.reverse(steps)
