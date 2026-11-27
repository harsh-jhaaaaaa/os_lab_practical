def bankers_algorithm(available, maximum, allocation):
    if len(maximum) != len(allocation): raise ValueError('Maximum and allocation must have same process count')
    n=len(allocation); m=len(available)
    need=[[maximum[i][j]-allocation[i][j] for j in range(m)] for i in range(n)]
    if any(x < 0 for row in need for x in row): raise ValueError('Allocation cannot exceed maximum')
    work=available[:]; finish=[False]*n; sequence=[]
    while len(sequence)<n:
        found=False
        for i in range(n):
            if finish[i] or any(need[i][j] > work[j] for j in range(m)): continue
            work=[work[j]+allocation[i][j] for j in range(m)]; finish[i]=True; sequence.append(i); found=True
        if not found: break
    return all(finish), sequence, need
