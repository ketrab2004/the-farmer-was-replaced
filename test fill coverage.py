import movement
import parallel

steps = 0
def step(x,y):
    global steps
    harvest()
    if get_ground_type() == Grounds.Soil:
        quick_print("i overlap error",x,y)
        a = 1/0
    till()
    steps += 1

def highlight(on_step, x1,y1, x0,y0):
    on_step(x0, y0)
    for y in range(y0 + 1, y1):
        move(North)
        on_step(x0, y)
    
    for x in range(x0 + 1, x1):
        move(East)
        on_step(x, y1)

def action(ax,ay, ix,iy):
    w = ax - ix
    h = ay - iy
    quick_print(ix,iy, ax,ay, ";", w,h, w*h)
    
    global step
    global steps
    do_a_flip()
    while True:
        #movement.fill(step, ax,ay, ix,iy)
        highlight(step, ax,ay, ix,iy)
        quick_print("steps:", steps)
        break

clear()
#parallel.split_vertical(action)
parallel.split_grid(action)
