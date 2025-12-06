def linear(m, x, b):
    return m*x + b

def slope_units(x_units, y_units):
    return y_units + "/" + x_units.rstrip('s') 

def print_equation(m, b, y_units, x_units):
    m=round(m, 2)
    b=round(b, 2)
    print("The equation of the line is y = ", m, slope_units(x_units, y_units), "+", b)
    
def mB_to_Pa(mB):
    return mB * 100

def kt_to_metric(kt):
    return kt / 1.944
