import sys
sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__file__), '..', '..'))
from test_utils import Test

# ./save.sh "add save script"

def calculate_exponent(num, exp):
    return num ** exp


Test.run("""
calculate_exponent(5, 5) ➞ 3125

calculate_exponent(10, 10) ➞ 10000000000

calculate_exponent(3, 3) ➞ 27
""")


def findLargestNum(nums):
    return max(nums)

Test.run("""
findLargestNum([4, 5, 1, 3]) ➞ 5

findLargestNum([300, 200, 600, 150]) ➞ 600

findLargestNum([1000, 1001, 857, 1]) ➞ 1001
""")

def find_smallest_num(lst):
  return min(lst)


Test.run("""
find_smallest_num([34, 15, 88, 2]) ➞ 2

find_smallest_num([34, -345, -1, 100]) ➞ -345

find_smallest_num([-76, 1.345, 1, 0]) ➞ -76

find_smallest_num([0.4356, 0.8795, 0.5435, -0.9999]) ➞ -0.9999

find_smallest_num([7, 7, 7]) ➞ 7
""")


def difference_max_min(lst):
    return max(lst) - min(lst)


Test.run("""
difference_max_min([10, 4, 1, 4, -10, -50, 32, 21]) ➞ 82
""")
# Smallest number is -50, biggest is 32.

Test.run("""
difference_max_min([44, 32, 86, 19]) ➞ 67
""")
# Smallest number is 19, biggest is 86.

def get_sum_of_elements(lst):
    return sum(lst)


Test.run("""
get_sum_of_elements([2, 7, 4]) ➞ 13

get_sum_of_elements([45, 3, 0]) ➞ 48

get_sum_of_elements([-2, 84, 23]) ➞ 105
""")

def num_to_dashes(num):
    return "-" * num

Test.run("""
num_to_dashes(1) ➞ "-"

num_to_dashes(5) ➞ "-----"

num_to_dashes(3) ➞ "---"
""")

def last_failed_check(results):
    for i in range(len(results) - 1, -1, -1):
        if results[i] == "fail":
            return i
    return -1

Test.run("""
last_failed_check(["pass", "fail", "pass", "fail"]) # 3

last_failed_check(["pass", "pass"]) # -1

last_failed_check(["fail", "pass"]) # 0
""")

print(range(4 - 1, -1, -1))
for i in range(4, -1, -1):
    print(i)


def how_many_times(num):
    return "Ed" +"a" * num + "bit"

Test.run("""
how_many_times(5) ➞ "Edaaaaabit"

how_many_times(0) ➞ "Edbit"

how_many_times(12) ➞ "Edaaaaaaaaaaaabit"
""")