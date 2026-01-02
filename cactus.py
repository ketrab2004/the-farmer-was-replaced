import prepare
import movement
import sort
import parallel

def setup():
    #change_hat(Hats.Cactus_Hat)
    pass

def plant_and_sort(dir=East, cmp=1, steps=get_world_size()):
    dir2 = movement.dir_flip[dir]
    values = list()
    for i in range(steps):
        plant(Entities.Cactus)
        val = measure()
        values.append(val)
        j = i
        while j >= 1 and cmp * (values[j - 1] - val) > 0:
            sort.swap(values, j-1, j)
            if j < i:
                move(dir2)
            swap(dir2)
            j -= 1
        for _ in range(j, i - 1):
            move(dir)
            
        if i >= steps - 1:
            break
        move(dir)
    
def plant_unsorted(dir=East, steps=get_world_size()):
    plant(Entities.Cactus)
    for i in range(steps - 1):
        move(dir)
        plant(Entities.Cactus)
    
def sort_planted(dir=South, cmp=1, steps=get_world_size()):
    min = 0
    max = steps - 1
    delta = 1
    while min != max:
        newMax = max - delta
        swapped = False
        for i in range(min, max, delta):
            if delta * cmp * (measure(dir) - measure()) > 0:
                swap(dir)
                newMax = i + delta
                swapped = True
            if i == max - delta and newMax != max:
                break
            move(dir)
        if not swapped:
            break
        dir = movement.dir_flip[dir]
        delta *= -1
        for _ in range(max + delta, newMax, delta):
            move(dir)
        max = min
        min = newMax

def iterate(
    x1=get_world_size(), y1=get_world_size(),
    x0=0, y0=0
):
    dir = East
    order = 1
    for i in range(y0, y1):
        def action():
            plant_unsorted(dir, x1-x0)
            sort_planted(movement.dir_flip[dir], order, x1-x0)
            #plant_and_sort(dir, order, x1-x0)
        if not spawn_drone(action):
            action()
            #dir = movement.dir_flip[dir]
            #order *= -1
        if i >= y1 - 1:
            break
        move(North)
    while not parallel.all_finished():
        pass
    
    dir2 = South
    order = 1
    for i in range(x0, x1):
        def action():
            sort_planted(dir2, order, y1-y0)
        if not spawn_drone(action):
            action()
            y = get_pos_y()
            new_y = y
            if abs(y0 - y) < abs(y1 - y):
                dir2 = North
                order = -1
                new_y = y0
            else:
                dir2 = South
                order = 1
                new_y = y1 - 1
            movement.skip_to(i,new_y, i,y)
        if i >= x1 - 1:
            break
        move(dir)
    while not parallel.all_finished():
        pass
    harvest()

if __name__ == "__main__":
    clear()
    prepare.tilling(Grounds.Soil)
    setup()
    while True:
        movement.skip_to(0,0)
        iterate()
