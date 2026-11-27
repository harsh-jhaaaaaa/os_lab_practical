from collections import deque


def fifo(pages, frames):
    if frames <= 0: raise ValueError('Number of frames must be positive')
    memory=[]; queue=deque(); faults=0
    for page in pages:
        if page not in memory:
            faults += 1
            if len(memory) == frames: memory.remove(queue.popleft())
            memory.append(page); queue.append(page)
    return faults


def lru(pages, frames):
    if frames <= 0: raise ValueError('Number of frames must be positive')
    memory=[]; faults=0
    for page in pages:
        if page in memory:
            memory.remove(page); memory.append(page)
        else:
            faults += 1
            if len(memory) == frames: memory.pop(0)
            memory.append(page)
    return faults
