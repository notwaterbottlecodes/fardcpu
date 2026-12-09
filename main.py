from processor import CPU
from assembler import assemble_file

program = assemble_file("assembly/fibonacci.fard")

cpu = CPU()
cpu.load_program(program)
cpu.run()
