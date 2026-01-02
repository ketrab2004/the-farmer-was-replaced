import pathfind

def can(x,y, dir):
    return can_move(dir)
visited = set()

#options = pathfind.possible_dirs(can,visited,10,12)
#quick_print(options)
options = [South, West, North, East]
quick_print(pathfind.best_dirs(6, 10, 10,12, options))

quick_print(num_unlocked(Entities.Tree))

