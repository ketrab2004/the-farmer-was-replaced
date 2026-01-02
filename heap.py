import sort

def left(i):
    return i * 2
def right(i):
    return left(i) + 1
def parent(i):
    return i // 2
def root():
    return 1

def new(init = [], comp = sort.default_comp):
    self = [comp]
    for val in init:
        hpush(self, val)
    return self

def hpush(self, val):
    self.append(val)
    i = len(self) - 1
    if i != root():
        sift_up(self, i)
    
def sift_up(self, i):
    comp = self[0]
    p = parent(i)
    while i != root() and comp(self[i], self[p]):
        sort.swap(self, i, p)
        i = p
        p = parent(i)

def hpop(self):
    s = size(self)
    if s <= 0:
        return None
    elif s > 1:
        sort.swap(self, root(), len(self) - 1)
    val = self.pop()
    sift_down(self, root())
    return val

def choose_sift_down_child(self, i):
    li = left(i)
    ri = right(i)
    max = len(self) - 1
    if li > max:
        return None
        
    comp = self[0]
    lm = comp(self[li], self[i])
    rm = ri <= max and comp(self[ri], self[i])
    if lm and (not rm or comp(self[li], self[ri])):
        return li
    elif rm:
        return ri
    return None


def sift_down(self, i):
    comp = self[0]
    child = choose_sift_down_child(self, i)
    while child != None:
        sort.swap(self, i, child)
        i = child
        child = choose_sift_down_child(self, i)

def size(self):
    return len(self) - 1