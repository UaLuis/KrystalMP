import toml, os

def gen_max(a, b):
    expr = f"(({a}) > ({b}) ? ({a}) : ({b}))"

    lines = []
    lines.append("#include <stdio.h>")
    lines.append("")
    lines.append("int main() {")
    lines.append(f'    printf("%d\\n", {expr});')
    lines.append("    return 0;")
    lines.append("}")
    return "\n".join(lines)

def gen_min(a, b):
    expr = f"(({a}) < ({b}) ? ({a}) : ({b}))"

    lines = []
    lines.append("#include <stdio.h>")
    lines.append("")
    lines.append("int main() {")
    lines.append(f'    printf("%d\\n", {expr});')
    lines.append("    return 0;")
    lines.append("}")
    return "\n".join(lines)

def gen_print(expr):
    lines = []
    lines.append("#include <stdio.h>")
    lines.append("")
    lines.append("int main() {")
    lines.append(f'    printf("%d\\n", {expr});')
    lines.append("    return 0;")
    lines.append("}")
    return "\n".join(lines)


def read_write_code():
    with open('main.krs', 'r') as file:
        code = toml.load(file)

    fun = code['main']['fun']

    if fun == 'print':
        expr = code['main'][fun]
        code_file_C = gen_print(expr)
        with open('test0.c', 'w') as c:
            c.write(code_file_C)
        return 'test0'

    elif fun == 'max':
        max1, max2 = code['main']['max1'], code['main']['max2']
        code_file_C = gen_max(max1, max2)
        with open('test1.c', 'w') as c:
            c.write(code_file_C)
        return 'test1'

    elif fun == 'min':
        min1, min2 = code['main']['min1'], code['main']['min2']
        code_file_C = gen_min(min1, min2)
        with open('test2.c', 'w') as c:
            c.write(code_file_C)
        return 'test2'

def make():
    codeName = read_write_code()
    if codeName == 'test0':
        os.system('gcc test0.c -o test0')
    elif codeName == 'test1':
        os.system('gcc test1.c -o test1')
    elif codeName == 'test3':
        os.system('gcc test2.c -o test2')
