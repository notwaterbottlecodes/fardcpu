import numpy as np

formats = {
    "LOAD": (int, int),
    "ADD": (int, int, int),
    "SUBTRACT": (int, int, int),
    "MULTIPLY": (int,int,int),
    "DIVIDE": (int, int, int),
    "POWER": (int, int, int),
    "FLOAD": (int, float),
    "FADD": (int, int, int),
    "FSUBTRACT": (int, int, int),
    "FMULTIPLY": (int, int, int),
    "FDIVIDE": (int, int, int),
    "FPOWER": (int, int, int),
    "STASH": (int, int),
    "FSTASH": (int, int),
    "JMP": (int),
    "SYBAU": (),
}

def assemble(source_code):
    program = []

    for line in source_code.strip().split("\n"):
        line = line.strip()

        if not line or line.startswith("#"):
            continue

        # tokenizer
        segments = line.replace(",", " ").split()
        opcode = segments[0].upper()
        args = segments[1:]

        if opcode not in formats:
            raise SyntaxError(f"{opcode} isn't valid lil bro")

        arg_types = formats[opcode]

        if len(args) != len(arg_types):
            raise SyntaxError(f"it's {len(arg_types)} args not {len(args)} args :skull:")

        converted_args = tuple(
            converter(arg) for converter, arg in zip(arg_types, args)
        )
        program.append((opcode,) + converted_args)

    return program

def assemble_file(filename):
    if filename.endswith(".fard"):
        with open(filename, "r") as f:
            source_code = f.read()
        return assemble(source_code)
    else:
        return "use fard files bor :skull:"

        
