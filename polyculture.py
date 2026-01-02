import prepare
import movement
import iteming
import water
import polyculturing

pc = None

def setup():
    change_hat(Hats.Wizard_Hat)
    prepare.tilling(Grounds.Soil)
    
    global pc
    pc = polyculturing.new()

def iterate(x1,y1, x0,y0):
    w = x1-x0
    h = y1-y0
    area = w * h
    
    target = Entities.Carrot
    mins = polyculturing.mins_from_entity(target, area//2)
    
    def step(x,y):
        global pc
        crop = get_entity_type()

        if can_harvest():
            harvest()
            polyculturing.pcremove(pc, x,y)
            crop = None
        else:
            water.try(crop)
    
        if crop == None:
            crop = polyculturing.get_desired(pc, x,y)
            crop = polyculturing.default_to_mins(crop, mins)
            crop = polyculturing.default_to_static(crop, target)
            
            plant(crop)
            polyculturing.pcadd(pc, x,y)
    movement.fill(step, x1,y1, x0,y0)

if __name__ == "__main__":
    clear()
    setup()
    def action(x1,y1, x0,y0):
        while True:
            iterate(x1,y1, x0,y0)
    import parallel
    parallel.split_grid(action)
    