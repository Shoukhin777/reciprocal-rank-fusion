# Created and owned by Shoukhin.
import unittest
from tool import fuse
def row(i,*docs,w=1):return dict(id=i,weight=w,documents=list(docs))
def run(*rows,k=10,c=60):return fuse(dict(rank_constant=c,k=k,rankings=list(rows)))
class Tests(unittest.TestCase):
    def test_shared(self):self.assertEqual(run(row("x","a","b"),row("y","b","c"))["results"][0]["id"],"b")
    def test_exact(self):self.assertEqual(run(row("x","a"),c=1)["results"][0]["score"],{"numerator":1,"denominator":2})
    def test_weight(self):self.assertEqual(run(row("x","a",w=2),row("y","b"))["results"][0]["id"],"a")
    def test_tie(self):self.assertEqual(run(row("x","b"),row("y","a"),k=1)["results"][0]["id"],"a")
    def test_empty_rank(self):self.assertEqual(run(row("x"))["results"],[])
    def test_order(self):
        a,b=row("x","a","b"),row("y","b","a");self.assertEqual(run(a,b),run(b,a))
    def test_count(self):self.assertEqual(run(row("x","a"),row("y","a"))["results"][0]["supporting_rankings"],2)
    def test_invalid(self):
        for rows in ([],[row("x"),row("x")],[row("x","a","a")],[row("x","a",w=True)]):
            with self.assertRaises(ValueError):run(*rows)
        with self.assertRaises(ValueError):run(row("x"),c=0)
