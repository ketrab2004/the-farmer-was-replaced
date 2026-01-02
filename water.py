water_mins = {
    Entities.Pumpkin: 0.3,
    Entities.Tree: 0.3,
    Entities.Carrot: 0.1,
    Entities.Sunflower: 0.15
}

def try(crop = get_ground_type()):
    if crop not in water_mins:
        return False
    if num_items(Items.Water) <= 0:
        return False
    if get_water() > water_mins[crop]:
        return False
    use_item(Items.Water)
    return True
