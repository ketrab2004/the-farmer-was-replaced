import movement
import parallel

def tilling(desired):
    def action(x1,y1, x0,y0):
        def step(x,y):
            if get_ground_type() != desired:
                till()
        movement.fill(step, x1,y1, x0,y0)
    parallel.split_grid(action)
    while not parallel.all_finished():
        pass
