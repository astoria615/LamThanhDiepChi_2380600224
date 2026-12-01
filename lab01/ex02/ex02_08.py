def divisible_by_5(bi_num):
    dec_num = int(bi_num, 2)
    if dec_num % 5 == 0:
        return True
    else:
        return False

bi_string = input("Enter string of binary numbers (divide by ','):")
bi_list= bi_string.split(',')
divisible_by_5_list = [num for num in bi_list if divisible_by_5(num)]

if len(divisible_by_5_list) > 0:
    ketqua = ', '.join(divisible_by_5_list)
    print("Divisible by 5 in the list", ketqua)
else:
    print("No number in the list is devisible by 5")