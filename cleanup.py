import movement
import parallel

harvestable = {
    Entities.Grass,
    Entities.Bush,
    Entities.Tree,
    Entities.Carrot,
    Entities.Pumpkin,
    Entities.Sunflower,
    Entities.Cactus
}

def step(x,y):
    while not can_harvest() and get_entity_type() in harvestable:
        pass
    harvest()

def action(x1,y1, x0,y0):
    movement.fill(step, x1,y1, x0,y0)

def cleanup(
    x1=get_world_size(), y1=get_world_size(),
    x0=0, y0=0
):
    if get_entity_type() == Entities.Hedge:
        import mazeing
        import walls
        dx,dy = measure()
        mazeing.dfs_follow_wall(walls.new(), dx,dy)
        
    if get_entity_type() == Entities.Treasure:
        harvest()
    
    parallel.split_grid(action, x1,y1, x0,y0)

if __name__ == "__main__":
    change_hat(Hats.Traffic_Cone)
    cleanup()
