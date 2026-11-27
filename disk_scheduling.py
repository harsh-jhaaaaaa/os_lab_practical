def fcfs_disk(requests, head):
    movement=0; current=head
    for r in requests: movement += abs(r-current); current=r
    return movement


def sstf(requests, head):
    remaining=requests[:]; movement=0; current=head
    while remaining:
        r=min(remaining,key=lambda x:(abs(x-current),x)); movement += abs(r-current); current=r; remaining.remove(r)
    return movement


def scan(requests, head, disk_size=200, direction='right'):
    if not 0 <= head < disk_size: raise ValueError('Head must be inside disk range')
    left=sorted([x for x in requests if x < head]); right=sorted([x for x in requests if x >= head]); movement=0; current=head
    if direction=='right':
        for r in right: movement += abs(r-current); current=r
        if left:
            movement += (disk_size-1)-current; current=disk_size-1
            for r in reversed(left): movement += abs(r-current); current=r
    else:
        for r in reversed(left): movement += abs(r-current); current=r
        if right:
            movement += current; current=0
            for r in right: movement += abs(r-current); current=r
    return movement
