import prepare
import movement
import parallel

def setup():
    change_hat(Hats.Sunflower_Hat)
    prepare.tilling(Grounds.Soil)

petal_range = range(15, 7-1, -1)

def plant_step(x,y):
    plant(Entities.Sunflower)

def iterate(
    x1=get_world_size(), y1=get_world_size(),
    x0=0, y0=0
):
    def action(x1,y1, x0,y0):
        movement.fill(plant_step, x1,y1, x0,y0)
    parallel.split_grid(action, x1,y1, x0,y0)
    while not parallel.all_finished():
        pass
    
    for petal in petal_range:
        def harvest_step(x,y):
            if measure() == petal:
                while not can_harvest():
                    import water
                    water.try(Entities.Sunflower)
                harvest()
        def action(x1,y1, x0,y0):
            movement.fill(harvest_step, x1,y1, x0,y0)
        parallel.split_grid(action, x1,y1, x0,y0)
        while not parallel.all_finished():
            pass

if __name__ == "__main__":
    clear()
    setup()
    while True:
        iterate()
        