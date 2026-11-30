def convert_decimal_to_octal( decimal_num:int)->str:
    if decimal_num < 0:
        raise ValueError("decimal number can not be nagative")
    if decimal_num == 0:
        return 0
    octal_str = " "
    
    while decimal_num > 0:
        remainder = decimal_num % 8
        octal_str = str (remainder) + octal_str
        decimal_num = decimal_num //8
        
    return octal_str
         
if __name__ == "__main__":
    try:
        decimal_num:int = int(input("enter a decimal number"))
        octal_str = convert_decimal_to_octal(decimal_num)
        print(octal_str)
    except Exception as e:
        print(type(e).__name__)
        print(str(e).__name__)