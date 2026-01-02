import movement
import pathfind
import queue
import parallel

def setup():
    pass

def eat_step(tail, x,y):
    queue.enqueue(tail, (x,y)) 

def regular_step(tail, x,y):
    queue.dequeue(tail)
    queue.enqueue(tail, (x,y))
    
def tail_to_dict(tail):
    d = dict()
    def peeker(i, v):
        global d
        d[v] = queue.size(tail) - i
        return True
    queue.peek_while(tail, peeker)
    return d

def iterate(
    x1=get_world_size(), y1=get_world_size(),
    x0=0, y0=0
):
    tail = queue.new()
    change_hat(Hats.Dinosaur_Hat)
    x,y = get_pos_x(), get_pos_y()
    route_to_tail = list()
    route_to_tail_i = 0
    dx,dy = measure()
    def step(x,y):
        global tail
        if dx == x and dy == y:
            eat_step(tail, x,y)
        else:
            regular_step(tail, x,y)

    while True:
        tail_dict = tail_to_dict(tail)
        def can_take_step(x,y, dir):
            if not pathfind.move_is_in_bounds(x,y,dir, x1,y1, x0,y0):
                return False
            
            ox,oy = movement.dir_to_offset[dir]
            x += ox
            y += oy
            #TODO take into account tail moving
            return (x,y) not in tail_dict
        
        success, path = pathfind.dfs(dx,dy, can_take_step, x,y)
        if success:
            route_to_tail_i = 2**32
            if not movement.follow_sath(step, path):
                quick_print(tail, tail_dict)
                return
            x,y = dx,dy
            dx,dy = measure()
            continue
            
        if len(route_to_tail) - route_to_tail_i <= 0:
            tail_end = queue.peek(tail)
            route_to_tail_i = 0
            tx,ty = tail_end
            success, route_to_tail = pathfind.bfs(tx,ty, can_take_step, x,y)
            if not success:
                moved = False
                for dir in movement.dirs:
                    if can_move(dir):
                        move(dir)
                        moved = True
                        ox,oy = movement.dir_to_offset[dir]
                        x += ox
                        y += oy
                        break
                if not moved:
                    return
                continue
        pos, dir = route_to_tail[route_to_tail_i]
        route_to_tail_i += 1
        ox,oy = movement.dir_to_offset[dir]
        x += ox
        y += oy
        move(dir)
        step(x,y)
                
    
    change_hat(Hats.Brown_Hat)
    
if __name__ == "__main__":
    clear()
    setup()
    iterate()
    #while True:
    #    iterate()
