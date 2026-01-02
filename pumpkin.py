import prepare
import movement

def setup():
    change_hat(Hats.Pumpkin_Hat)
    prepare.tilling(Grounds.Soil)

unready = list()
def step_fill(x,y):
    global unready
    unready.append((x,y))
    if get_entity_type() != Entities.Pumpkin:
        plant(Entities.Pumpkin)

def iterate(
    x1=get_world_size(), y1=get_world_size(),
    x0=0, y0=0
):
    movement.fill(step_fill, x1,y1, x0,y0)

    x,y = x0,y0
    i = 0
    while len(unready) > 0:
        dx,dy = unready[i]
        movement.skip_to(dx,dy, x,y)
        x,y = dx,dy
        typ = get_entity_type()
        if typ != Entities.Pumpkin:
            plant(Entities.Pumpkin)
            if len(unready) <= 8:
                import water
                water.try(Entities.Pumpkin)
        elif can_harvest():
            unready.pop(i)
            i -= 1
        i += 1
        l = len(unready)
        if i >= l:
            i -= l

if __name__ == "__main__":
    clear()
    setup()
    def action(x1,y1, x0,y0):
        iterate(x1,y1, x0,y0)
    import parallel
    while True:
        parallel.split_grid(action)
        while not parallel.all_finished():
            pass
        harvest()
    