import movement
import prepare
import water
import iteming
import polyculturing

pc = None

def setup():
    change_hat(Hats.Tree_Hat)
    prepare.tilling(Grounds.Soil)
    
    global pc
    pc = polyculturing.new()

def step(x,y):
    global pc
    
    expected = Entities.Tree
    if (x+y) % 2 != 0:
        expected = Entities.Bush
    
    if can_harvest():
        harvest()
        polyculturing.pcremove(pc, x,y)
    else:
        water.try(get_entity_type())
        
    crop = polyculturing.get_desired(pc, x,y)
    crop = polyculturing.default_to_static(crop, expected)
    
    if plant(crop) and crop in iteming.to_entity[Items.Wood]:
        polyculturing.pcadd(pc, x,y)

def iterate(
    x1=get_world_size(), y1=get_world_size(),
    x0=0, y0=0
):
    global space
    space = False
    
    movement.fill(step, x1,y1, x0,y0)

if __name__ == "__main__":
    clear()
    setup()
    def action(x1,y1, x0,y0):
        while True:
            iterate(x1,y1, x0,y0)
    import parallel
    parallel.split_grid(action)
    