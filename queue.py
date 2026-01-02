import math
import sort

QSTART = 0
QSIZE = 1
QLIST = 2

def new(init = []):
    self = [0,0,[]]
    for item in init:
        enqueue(self, item)
    return self

def size(self):
    return self[QSIZE]

def capacity(self):
    return len(self[QLIST])

def wrap_index(self, i):
    return i % capacity(self)

def shrink(self):
    new = list()
    for i in range(self[QSIZE]):
        i = wrap_index(self, self[QSTART] + i)
        new.append(self[QLIST][i])
    self[QSTART] = 0
    self[QLIST] = new

def enqueue(self, item):
    cutoff = capacity(self)
    if size(self) >= cutoff:
        move_count = self[QSTART] + self[QSIZE] - cutoff
        for i in range(math.max(capacity(self), 4)):
            self[QLIST].append(None)
        for i in range(move_count):
            sort.swap(self[QLIST], i, cutoff + i)
        
    i = wrap_index(self, self[QSTART] + self[QSIZE])
    self[QLIST][i] = item
    self[QSIZE] += 1
        
def dequeue(self):
    if size(self) <= 0:
        return None
    item = self[QLIST][self[QSTART]]
    self[QLIST][self[QSTART]] = None
    self[QSIZE] -= 1
    if size(self) <= 0:
        self[QSTART] = 0
    else:
        self[QSTART] = wrap_index(self, self[QSTART] + 1)
    return item

def peek_n(self, n=0):
    if size(self) <= 0:
        return None
    return self[QLIST][wrap_index(self, self[QSTART] + n)]

def peek(self):
    return peek_n(self, 0)

def peek_while(self, peeker):
    for i in range(size(self)):
        index = wrap_index(self, self[QSTART] + i)
        if not peeker(i, self[QLIST][index]):
            break
