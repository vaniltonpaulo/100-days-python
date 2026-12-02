def convertToBase13(num):
        if num == 0:
            return "0"
        
        base13_digits = "0123456789ABC"
        digits =  ""
        positive = abs(num)
        
        while positive > 0:
            digits = base13_digits[positive % 13] + digits
            positive = positive // 13
        
        reversed_digits = digits[::-1]
        if num < 0:
            return "-" + reversed_digits
        else:
            return reversed_digits



def is_same_stripes(matrix):
	# Start from the second row
    for i in range(1, len(matrix)):  
    	# Start from the second column
        for j in range(1, len(matrix[i])):  
            if matrix[i][j] != matrix[i-1][j-1]:
                return False            
    return True



def convertToBase13(num): 
  """
    num: integer 
    return: base-13 number (str)
  """
  dig13 = '0123456789ABC'
    
  # base case
  if num == 0:
    return '0'

  # creates the negative case and recursively solves
  if num < 0: 
    return '-' + convertToBase13(-num)

  # num < 13 is already defined by position in dig13
  if num < 13:
    return dig13[num]

  # uses modulo and recursion
  return convertToBase13(num // 13) + dig13[num % 13]


def is_same_stripes(matrix):
  for i in range(1, len(matrix)):
    for j in range(1, len(matrix)):
      if matrix[i][j] != matrix[i-1][j-1]:
        return False
  return True


def factorial(n):
  if n == 0:
    return 1
  else:
    return n * factorial(n-1)


def intersection(a, b):
  intersection_list = [value for value in a if value in b]
  return intersection_list


def intersection(a, b):
  intersection_list = [value for value in a if value in b]
  return intersection_list


def another_one(digits):
    # Start from the last digit
    i = len(digits) - 1
    while i >= 0 and digits[i] == 9:
        # Change all 9s to 0
        digits[i] = 0
        i -= 1

    # If we found a non-9 digit, just add 1
    if i >= 0:
        digits[i] += 1
        return digits
    else:
        # All digits were 9, so add a leading 1
        return [1] + digits


def weakest_strong_link(strength):
    m = len(strength)
    n = len(strength[0])
    
    # Initializing min_rows with zeros for each row
    min_rows = [0] * m  
    # Initializing max_cols with zeros for each column
    max_cols = [0] * n  
    
    # Finding the minimums in each row 
    for i in range(m):
        min_rows[i] = min(strength[i])

    # Finding the maximum in each column
    for j in range(n):
        cur_max = 0
        for i in range(m):
            cur_max = max(cur_max, strength[i][j])
        max_cols[j] = cur_max
    
    for i in range(m):
        for j in range(n):
            if strength[i][j] == min_rows[i] and strength[i][j] == max_cols[j]:
                return strength[i][j]
    
    return -1

def fizz_buzz_sum(target):
  sum = 0
  for i in range(target):
    if (i % 3 == 0) or (i % 5 == 0):
      sum += i
  return sum