# OS Resource Management Simulator

Integrated Python + Bash college project simulating major operating-system resource-management functions.

## Modules
- CPU scheduling: FCFS, SJF, Priority, Round Robin
- Memory management: FIFO and LRU page replacement
- Deadlock: Banker's safety algorithm
- Disk scheduling: FCFS, SSTF, SCAN
- Reporting: CSV results, performance chart, activity log
- Testing: Python unittest suite
- Bash integration: run.sh, run_tests.sh, START.command, TEST.command

## macOS quick start
1. Extract this ZIP.
2. Open the extracted folder in Finder.
3. Double-click `START.command`.
4. If macOS blocks it, right-click `START.command` → Open → Open.

Or use Terminal:
```bash
cd ~/Downloads/os-resource-manager-direct
chmod +x START.command TEST.command run.sh run_tests.sh
./run.sh
```

Run tests:
```bash
./run_tests.sh
```

## Outputs
After selecting **Run Complete Analysis**, check `output/` for:
- `results.csv`
- `performance_chart.png`
- `activity.log`

## Project architecture
`main.py` → CPU / Memory / Deadlock / Disk → Reporting → CSV + Chart + Log
