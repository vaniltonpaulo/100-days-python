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