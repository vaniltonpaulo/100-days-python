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