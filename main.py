import toml

with open('main.krs', 'r') as f:
    code = toml.load(f)

def read_code(file):
    fun = file['main']['fun']
    return fun

def run_code(fun, file):
    if fun == 'print':
        print(file['main'][fun])

    elif fun == 'max':
        print(max(file['main']['max1'], file['main']['max2']))

    elif fun == 'min':
        print(min(file['main']['min1'], file['main']['min2']))


run_code(read_code(code), code)
