def new():
    return dict()

def get_wall_for_cell(self, x,y):
    pos = (x,y)
    if pos in self:
        return self[pos]
    l = [False, False]
    self[pos] = l
    return l

def get_pos_index(x,y, dir):
    if dir == East:
        return (x+1, y), 1
    elif dir == South:
        return (x, y-1), 0
    elif dir == North:
        return (x,y), 0
    elif dir == West:
        return (x,y), 1

def wset(walls, x,y, dir, is_wall):
    (x,y), i = get_pos_index(x,y, dir)
    get_wall_for_cell(walls, x,y)[i] = is_wall

def wget(walls, x,y, dir):
    (x,y), i = get_pos_index(x,y, dir)
    return get_wall_for_cell(walls, x,y)[i]

def wmerge(walls, merger):
    for pos in merger:
        walls[pos] = merger[pos]

def wfill_merge(walls, merger):
    for pos in merger:
        if pos not in walls:
            walls[pos] = merger[pos]
            continue
        for i in range(len(walls[pos])):
            walls[pos][i] = walls[pos][i] or merger[pos][i]
        