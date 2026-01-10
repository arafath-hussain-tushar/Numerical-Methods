def linearSpline(x, x_list, y_list):
    length1 = len(x_list)
    length2 = len(y_list)
    if length1 != length2:
        return "Error: Lengths are not the same"
    
    x0 = None
    x1 = None
    y0 = None
    y1 = None

    for i in range(length1):
        if x > x_list[i] and x < x_list[i+1]:
            x0 = x_list[i]
            x1 = x_list[i+1]
            y0 = y_list[i]
            y1 = y_list[i+1]

            break
    result = ((y1 - y0) / (x1 - x0)) * (x - x0) + y0

    return result

x_list = [1,6,7,9,12,20]
y_list = [2,8,6,10,14,41]
x = 5
result = linearSpline(x, x_list, y_list)
print(f"Result: {result}")
