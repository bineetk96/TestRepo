def func1():
    my_list = [11,22,33,4,55,22,55,33]
    res = list(dict.fromkeys(my_list))
    print(res)
func1()