import csv, os


def save_results(results, filename):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename,'w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=['algorithm','metric','value']); writer.writeheader(); writer.writerows(results)


def create_chart(results, filename):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print('Matplotlib is not installed; chart skipped.')
        return False
    algorithms=[r['algorithm'] for r in results]; values=[r['value'] for r in results]
    plt.figure(figsize=(9,5)); plt.bar(algorithms,values); plt.title('CPU Scheduling - Average Waiting Time'); plt.xlabel('Algorithm'); plt.ylabel('Average Waiting Time'); plt.tight_layout(); plt.savefig(filename,dpi=160); plt.close(); return True
