from processor import CPU
from assembler import assemble_file

program = assemble_file("assembly/helloworld.fard")

cpu = CPU()
cpu.load_program(program)
cpu.run()
