import movement

steps = set()

def action(x,y):
    global steps
    harvest()
    steps.add((x,y))

def a():
    while get_ground_type() == Grounds.Grassland:
        pass
    s = get_tick_count()
    movement.fill_full(action)
    s = get_tick_count() - s
    global steps
    quick_print("finished fill_full", len(steps), s)

def b():
    while get_ground_type() == Grounds.Grassland:
        pass
    s = get_tick_count()
    movement.fill(action)
    s = get_tick_count() - s
    global steps
    quick_print("finished fill", len(steps), s)
    
clear()
spawn_drone(b)
spawn_drone(a)
quick_print("START!")
do_a_flip()
till()
