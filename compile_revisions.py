"""Build a separate set of dated tasks without modifying the initial pilot."""
from compile_packets import compile_packets
from revision import ROOT,generate
if __name__=='__main__':compile_packets(ROOT/'revision_tasks',generate())
