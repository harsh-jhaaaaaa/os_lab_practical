def fcfs(processes):
    time = 0; results = []
    for p in processes:
        start = max(time, p['arrival']); completion = start + p['burst']
        results.append({'pid': p['pid'], 'waiting': start-p['arrival'], 'turnaround': completion-p['arrival'], 'completion': completion})
        time = completion
    return results


def sjf(processes):
    remaining = [p.copy() for p in processes]; time = 0; results = []
    while remaining:
        available = [p for p in remaining if p['arrival'] <= time]
        if not available:
            time = min(p['arrival'] for p in remaining); continue
        current = min(available, key=lambda p: (p['burst'], p['arrival'], p['pid']))
        start = time; completion = start + current['burst']
        results.append({'pid': current['pid'], 'waiting': start-current['arrival'], 'turnaround': completion-current['arrival'], 'completion': completion})
        time = completion; remaining.remove(current)
    return results


def priority_scheduling(processes):
    remaining = [p.copy() for p in processes]; time = 0; results = []
    while remaining:
        available = [p for p in remaining if p['arrival'] <= time]
        if not available:
            time = min(p['arrival'] for p in remaining); continue
        current = min(available, key=lambda p: (p['priority'], p['arrival'], p['pid']))
        start = time; completion = start + current['burst']
        results.append({'pid': current['pid'], 'waiting': start-current['arrival'], 'turnaround': completion-current['arrival'], 'completion': completion})
        time = completion; remaining.remove(current)
    return results


def round_robin(processes, quantum):
    if quantum <= 0: raise ValueError('Quantum must be positive')
    ordered = sorted([p.copy() for p in processes], key=lambda p: (p['arrival'], p['pid']))
    remaining = {p['pid']: p['burst'] for p in ordered}; arrivals = {p['pid']: p['arrival'] for p in ordered}
    queue=[]; results={}; time=0; i=0
    while len(results) < len(ordered):
        while i < len(ordered) and ordered[i]['arrival'] <= time:
            queue.append(ordered[i]); i += 1
        if not queue:
            time = ordered[i]['arrival']; continue
        p=queue.pop(0); pid=p['pid']; run=min(quantum, remaining[pid]); time += run; remaining[pid] -= run
        while i < len(ordered) and ordered[i]['arrival'] <= time:
            queue.append(ordered[i]); i += 1
        if remaining[pid] > 0: queue.append(p)
        else:
            completion=time; turnaround=completion-arrivals[pid]
            results[pid]={'pid':pid,'waiting':turnaround-p['burst'],'turnaround':turnaround,'completion':completion}
    return list(results.values())


def calculate_averages(results):
    if not results: return 0.0, 0.0
    return (sum(x['waiting'] for x in results)/len(results), sum(x['turnaround'] for x in results)/len(results))
