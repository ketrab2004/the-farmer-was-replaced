import movement

def setup():
    change_hat(Hats.Wizard_Hat)

def plant_step(x,y):
    if (x+y) % 2 == 0:
        plant(Entities.Tree)

def substance_step(x,y):
    if (x*3 + y) % 5 == 0:
        use_item(Items.Weird_Substance)

def harvest_step(x,y):
    while not can_harvest():
        pass
    harvest()
    
def iterate(
    x1=get_world_size(), y1=get_world_size(),
    x0=0, y0=0
):
    movement.fill(plant_step, x1,y1, x0,y0)
    movement.fill(substance_step, x1,y1, x0,y0)
    movement.fill(harvest_step, x1,y1, x0,y0)

if __name__ == "__main__":
    clear()
    setup()
    def action(x1,y1, x0,y0):
        while True:
            iterate(x1,y1, x0,y0)
    import parallel
    parallel.split_grid(action)
