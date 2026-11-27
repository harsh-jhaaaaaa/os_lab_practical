import unittest
from modules.cpu_scheduling import fcfs,sjf,priority_scheduling,round_robin
from modules.memory_management import fifo,lru
from modules.deadlock import bankers_algorithm
from modules.disk_scheduling import fcfs_disk,sstf,scan

class TestOSManager(unittest.TestCase):
    def setUp(self):
        self.p=[{'pid':'P1','arrival':0,'burst':5,'priority':2},{'pid':'P2','arrival':1,'burst':3,'priority':1},{'pid':'P3','arrival':2,'burst':8,'priority':4}]
    def test_cpu(self):
        for fn in (fcfs,sjf,priority_scheduling): self.assertEqual(len(fn(self.p)),3)
        self.assertEqual(len(round_robin(self.p,2)),3)
    def test_memory(self):
        self.assertEqual(fifo([1,2,3,1,4],3),4); self.assertEqual(lru([1,2,3,1,4],3),4)
    def test_banker(self):
        a=[3,3,2]; m=[[7,5,3],[3,2,2],[9,0,2],[2,2,2],[4,3,3]]; al=[[0,1,0],[2,0,0],[3,0,2],[2,1,1],[0,0,2]]
        safe,seq,_=bankers_algorithm(a,m,al); self.assertTrue(safe); self.assertEqual(len(seq),5)
    def test_disk(self):
        req=[98,183,37,122,14,124,65,67]
        self.assertEqual(fcfs_disk(req,53),640); self.assertEqual(sstf(req,53),236); self.assertEqual(scan(req,53,200),331)
    def test_invalid_values(self):
        with self.assertRaises(ValueError): fifo([1,2],0)
        with self.assertRaises(ValueError): round_robin(self.p,0)

if __name__=='__main__': unittest.main(verbosity=2)
