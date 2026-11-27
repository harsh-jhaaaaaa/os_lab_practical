import json, os
from datetime import datetime
from config import APP_NAME, LOG_FILE, RESULTS_FILE, CHART_FILE
from modules.cpu_scheduling import fcfs, sjf, priority_scheduling, round_robin, calculate_averages
from modules.memory_management import fifo, lru
from modules.deadlock import bankers_algorithm
from modules.disk_scheduling import fcfs_disk, sstf, scan
from modules.reporting import save_results, create_chart


def log_activity(message):
    os.makedirs('output',exist_ok=True)
    with open(LOG_FILE,'a') as f: f.write(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {message}\n")


def load_data():
    with open('data/sample_input.json') as f: return json.load(f)


def show_cpu(data):
    print('\n========== CPU SCHEDULING ==========')
    p=data['processes']; algorithms={'FCFS':fcfs(p),'SJF':sjf(p),'Priority':priority_scheduling(p),'Round Robin':round_robin(p,data['round_robin_quantum'])}; report=[]
    for name,res in algorithms.items():
        w,t=calculate_averages(res); print(f'\n{name}'); print('-'*45)
        for r in res: print(f"{r['pid']} | Waiting={r['waiting']} | Turnaround={r['turnaround']}")
        print(f'Average Waiting Time: {w:.2f}'); print(f'Average Turnaround Time: {t:.2f}')
        report += [{'algorithm':name,'metric':'avg_waiting','value':round(w,2)},{'algorithm':name,'metric':'avg_turnaround','value':round(t,2)}]
    save_results(report,RESULTS_FILE); create_chart([r for r in report if r['metric']=='avg_waiting'],CHART_FILE); log_activity('CPU scheduling analysis completed')


def show_memory(data):
    pages=data['pages']; frames=data['memory_frames']; print('\n========== MEMORY MANAGEMENT =========='); print(f'Page Reference String: {pages}'); print(f'Frames: {frames}'); print(f'FIFO Page Faults: {fifo(pages,frames)}'); print(f'LRU Page Faults: {lru(pages,frames)}'); log_activity('Memory management analysis completed')


def show_deadlock(data):
    b=data['banker']; safe,seq,need=bankers_algorithm(b['available'],b['maximum'],b['allocation']); print('\n========== DEADLOCK DETECTION =========='); print('Need Matrix:'); [print(row) for row in need]
    if safe: print('\nSystem Status: SAFE'); print('Safe Sequence:', ' -> '.join(f'P{i}' for i in seq))
    else: print('\nSystem Status: UNSAFE'); print('No safe sequence exists.')
    log_activity("Banker's algorithm executed")


def show_disk(data):
    d=data['disk']; print('\n========== DISK SCHEDULING =========='); print(f"Requests: {d['requests']}"); print(f"Initial Head Position: {d['head']}"); print(f"FCFS Total Head Movement: {fcfs_disk(d['requests'],d['head'])}"); print(f"SSTF Total Head Movement: {sstf(d['requests'],d['head'])}"); print(f"SCAN Total Head Movement: {scan(d['requests'],d['head'],d['disk_size'])}"); log_activity('Disk scheduling analysis completed')


def menu():
    data=load_data()
    while True:
        print('\n'+'='*60); print(f'{APP_NAME} v1.0'); print('='*60); print('1. CPU Scheduling\n2. Memory Management\n3. Deadlock Detection\n4. Disk Scheduling\n5. Run Complete Analysis\n6. Exit')
        choice=input('\nEnter your choice: ').strip()
        if choice=='1': show_cpu(data)
        elif choice=='2': show_memory(data)
        elif choice=='3': show_deadlock(data)
        elif choice=='4': show_disk(data)
        elif choice=='5': show_cpu(data); show_memory(data); show_deadlock(data); show_disk(data)
        elif choice=='6': log_activity('Application closed'); print('Exiting application...'); break
        else: print('Invalid choice. Please enter 1-6.')


if __name__=='__main__':
    try: menu()
    except FileNotFoundError: print('ERROR: Required input file was not found.')
    except json.JSONDecodeError: print('ERROR: sample_input.json contains invalid JSON.')
    except KeyboardInterrupt: print('\nApplication interrupted.')
    except Exception as e: print(f'ERROR: {e}')
