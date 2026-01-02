import prepare
import movement
import parallel

def setup():
    change_hat(Hats.Sunflower_Hat)
    prepare.tilling(Grounds.Soil)

leaderboard = dict()
petal_range = range(15, 7-1, -1)

def step(x,y):
    global leaderboard
    global max_petals
    plant(Entities.Sunflower)
    petals = measure()
    if not petals:
        return

    if petals not in leaderboard:
        leaderboard[petals] = [(x,y)]
    else:
        leaderboard[petals].append((x,y))

def split_leaderboard_slot(slot):
    n = len(slot)
    d = parallel.maxd()
    base = n // d
    extra = n % d
    start = 0
    for i in range(d):
        count = base
        if i < extra:
            count += 1
        end = start + count
        def action():
            for j in range(start, end):
                dx,dy = slot[j]
                movement.skip_to(dx,dy)
                while not can_harvest():
                    import water
                    water.try(Entities.Sunflower)
                harvest()
        if not spawn_drone(action):
            action()
        start += count
    while not parallel.all_finished():
        pass

def iterate(
    x1=get_world_size(), y1=get_world_size(),
    x0=0, y0=0
):
    global leaderboard
    global max_petals
    leaderboard = dict()
    
    movement.skip_to(0,0)
    movement.fill(step, x1,y1, x0,y0)
    x,y = x0,y0
    for petal in petal_range:
        if petal not in leaderboard:
            continue
        ls = leaderboard[petal]
        split_leaderboard_slot(ls)
        continue
        for dx,dy in leaderboard[petal]:
            movement.skip_to(dx,dy, x,y)
            while not can_harvest():
                pass
            harvest()
            x,y = dx,dy

    movement.skip_to(x0,y0, x,y)

if __name__ == "__main__":
    clear()
    setup()
    while True:
        iterate()
