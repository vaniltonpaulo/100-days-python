import sys
sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__file__), '..', '..'))
from test_utils import Test

def swap_case(s):
    return s.swapcase()

swap_case("HackerRank.com presents Pythonist 2.")