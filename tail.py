T_END = 0
T_FRONT = 1
T_LENGTH = 2
T_NEXT_I = 3
T_MAP = 4

def new(x=get_pos_x(), y=get_pos_y()):
    pos = (x,y)
    return [pos, pos, 0, 0, {pos: (None, None, 0)}]

def i_to_relative(self, i):
    return self[T_LENGTH] - (self[T_NEXT_I] - i)

def tget(self, x=get_pos_x(), y=get_pos_y()):
    if (x,y) not in self[T_MAP]:
        return None
    prev, next, i = self[T_MAP][(x,y)]
    return prev, next, i_to_relative(self, i)
    
def tadd(self, x=get_pos_x(), y=get_pos_y()):
    m = self[T_MAP]
    if (x,y) in m:
        a = 1/0
        return
    
    self[T_NEXT_I] += 1
    i = self[T_NEXT_I]
    m[(x,y)] = (self[T_FRONT], None, i)
    
    prev, _, i = m[self[T_FRONT]]
    m[self[T_FRONT]] = (prev, (x,y), i)
    
    self[T_FRONT] = (x,y)
    self[T_LENGTH] += 1
    
def tpop(self):
    if self[T_LENGTH] <= 0:
        return
    
    _, next, popped_i = self[T_MAP][self[T_END]]
    self[T_MAP].pop(self[T_END])
    
    _, nextnext, i = self[T_MAP][next]
    self[T_MAP][next] = (None, nextnext, i)
    self[T_END] = next
    
    self[T_LENGTH] -= 1
    return i_to_relative(self, popped_i)
