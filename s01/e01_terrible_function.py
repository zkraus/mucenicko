import json
import os.path

DATA_DIR = os.path.join(os.path.dirname(__file__),'data')

# Mucenicko to je moje Potesenicko No.1
# Task: Please refactor terrible function below
# Hints:
# * extract any repeating parts of code, make it parametrized
# * feel free to change loop styles to make it more readable
# * do not change the result of the fuction nor the input values
# * you may rename the files, variables, and the function itself


# terrible function below
def terrible_function():

    f = open(f'{DATA_DIR}/data_a.json')
    a = json.load(f)
    f.close()

    x = []
    x = x + a

    f = open(f'{DATA_DIR}/data_b.json')
    b = json.load(f)
    f.close()

    i =0
    while i < len(b):
        x[i] = x[i] + b[i]
        i = i + 1

    f = open(f'{DATA_DIR}/C.json')
    c = json.load(f)
    f.close()

    for i in range(len(c)):
        x[i] = x[i] +c[i]

    print(x)
    return x

# HINT: don't forget to fix this call, and make proper main entry point
terrible_function()

# For this first exercise, the test is provided here
# The same test is also available in tests/
def test_happy():
    assert terrible_function() == [10, 7, -101, 4, 13]
