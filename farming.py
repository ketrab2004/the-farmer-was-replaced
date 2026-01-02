import iteming
import prepare
import parallel

import grass
import bush
import tree
import carrot
import polyculture
import pumpkin
import sunflower_brute
import sunflower_boring
import fert_substance
import dup_substance
import maze
import cactus
import dinosaur

def farm_grass(min):
    prepare.tilling(Grounds.Grassland)
    grass.setup()
    def action(x1,y1, x0,y0):
        while num_items(Items.Hay) < min:
            grass.iterate(x1,y1, x0,y0)
    parallel.split_grid(action)
    prepare.tilling(Grounds.Soil)

def farm_wood(min):
    wooder = bush
    if num_unlocked(Entities.Tree) > 0:
        wooder = tree
        
    wooder.setup()
    def action(x1,y1, x0,y0):
        while num_items(Items.Wood) < min:
            wooder.iterate(x1,y1, x0,y0)
    parallel.split_grid(action)

def farm_carrot(min):
    carrot.setup()
    def action(x1,y1, x0,y0):
        while num_items(Items.Carrot) < min:
            carrot.iterate(x1,y1, x0,y0)
    parallel.split_grid(action)

def farm_pumpkin(min):
    pumpkin.setup()
    def action(x1,y1, x0,y0):
        while num_items(Items.Pumpkin) < min:
            pumpkin.iterate(x1,y1, x0,y0)
    parallel.split_grid(action)

def farm_power(min):
    sunflower = sunflower_brute
    if parallel.maxd() >= 4:
        sunflower = sunflower_boring
        
    sunflower.setup()
    def action(x1,y1, x0,y0):
        while num_items(Items.Power) < min:
            sunflower.iterate(x1,y1, x0,y0)
    parallel.split_grid(action)

def farm_weird_substance(min):
    # use fertilizer until enough, then dupe
    pass

def farm_gold(min):
    maze.setup()
    while num_items(Items.Gold) < min:
        # less iterations to stop earlier
        maze.iterate(x1,y1, x0,y0)

def farm_cactus(min):
    cactus.setup()
    while num_items(Items.Cactus) < min:
        cactus.iterate(x1,y1, x0,y0)

def farm_bone(min):
    dinosaur.setup()
    while num_items(Items.Bone) < min:
        dinosaur.iterate(x1,y1, x0,y0)

items_in_order = [
    Items.Hay,
    Items.Wood,
    Items.Carrot,
    Items.Power,
    Items.Pumpkin,
    Items.Cactus,
    Items.Weird_Substance,
    Items.Gold,
    Items.Bone
]
item_to_farm = {
    Items.Hay: farm_grass,
    Items.Wood: farm_wood,
    Items.Carrot: farm_carrot,
    Items.Power: farm_power,
    Items.Pumpkin: farm_pumpkin,
    Items.Cactus: farm_cactus,
    Items.Weird_Substance: farm_weird_substance,
    Items.Gold: farm_gold,
    Items.Bone: farm_bone
}

def farm_single_until_min(item, min):
    return item_to_farm[item](min)

def farm_until_min(mins):
    # add required mins
    
    for item in items_in_order:
        if item not in mins:
            continue
        farm_single_until_min(item, mins[item])

def farm_for_cost(cost):
    pass
