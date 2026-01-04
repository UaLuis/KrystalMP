import toml
import makeBinar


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

def cli():
    cli = str(input("> "))

    if cli == "help":
        print("Command: run, make")

    elif cli == "run":
        with open('main.krs', 'r') as file:
            code = toml.load(file)

        fun = read_code(code)
        run_code(fun, code)

    elif cli == "make":
        makeBinar.make()
        print("Name of file: test")

if __name__ == "__main__":
    cli()