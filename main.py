import math

angle = float(input("Enter the angle: "))
trig_operator = input("Choose sin, cos or tan: ")

if trig_operator == "sin":
    sin_value = math.sin(angle)
    print("Sine of the angle is:", sin_value)
elif trig_operator == "cos":
    cos_value = math.cos(angle)
    print("Cosine of the angle is:", cos_value)
else:
    tan_value = math.tan(angle)
    print("Tangent of the angle is:", tan_value)
