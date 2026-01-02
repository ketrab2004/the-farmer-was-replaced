import iteming

PC_DESIRED = 0
PC_ORIGIN = 1

def new():
    return [dict(), dict()]

def pcadd(pc, x=get_pos_x(), y=get_pos_y()):
    typ, pos = get_companion()
    pc[PC_DESIRED][pos] = typ
    pc[PC_ORIGIN][(x,y)] = pos
    
def pcremove(pc, x=get_pos_x(), y=get_pos_y()):
    if (x,y) not in pc[PC_ORIGIN]:
        return
    pos = pc[PC_ORIGIN][(x,y)]
    if pos in pc[PC_DESIRED]:
        pc[PC_DESIRED].pop(pos)

def get_desired(pc, x=get_pos_x(), y=get_pos_y()):
    if (x,y) in pc[PC_DESIRED]:
        return pc[PC_DESIRED][(x,y)]
    return None

def default_to_least(desired, defaults = [
    Entities.Grass,
    Entities.Tree, Entities.Bush,
    Entities.Carrot
]):
    if desired != None:
        return desired
    min = 2**32
    for entity in defaults:
        num = num_items(iteming.from_entity[entity])
        if num < min:
            min = num
            desired = entity
    return desired

def mins_from_entity(
    entity=Entities.Carrot,
    count=get_world_size()//10
):
    cost = get_cost(entity)
    mins = list()
    for item in cost:
        mins.append((
            item,
            iteming.to_entity[item],
            cost[item]
        ))
    return mins

def default_to_mins(desired, mins=mins_from_entity()):
    if desired != None:
        return desired
    for item, entity, count in mins:
        if num_items(item) < count:
            return entity
    return None

def default_to_static(desired, default=Entities.Carrot):
    if desired != None:
        return desired
    return default
