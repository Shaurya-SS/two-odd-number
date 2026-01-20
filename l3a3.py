def two(arr, size):
    xoro = arr[0]

    x=0
    y=0
    Setbit = 0
    for i in range(1, size):
        xoro = xoro ^ arr[i]
    Setbit = xoro & ~(xoro - 1)

    for i in range(size):
        if(arr[i] & Setbit):
            x = x ^ arr[i]
        else:
            y = y ^ arr[i]

    print("\nThe two ODD element are ",x,"& ", y)

arr = []
arr_size = int(input("Enetr size of the array : "))

for i in range(0, arr_size):
    z = int(input("Enter element: "))
    arr.append(z)

two(arr, arr_size)
