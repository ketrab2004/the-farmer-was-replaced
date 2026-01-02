import prepare
import movement
import water

def setup():
    change_hat(Hats.Sunflower_Hat)
    prepare.tilling(Grounds.Soil)

def step(x,y):
    if can_harvest():
        harvest()
    else:
        water.try(Entities.Sunflower)
    plant(Entities.Sunflower)

def iterate(
    x1=get_world_size(), y1=get_world_size(),
    x0=0, y0=0
):
    movement.fill(step, x1,y1, x0,y0)

if __name__ == "__main__":
    clear()
    setup()
    def action(x1,y1, x0,y0):
        while True:
            iterate(x1,y1, x0,y0)
    import parallel
    parallel.split_grid(action)
    