from processor import CPU
from assembler import assemble_file

program = assemble_file("thing.fard")

cpu = CPU()
cpu.load_program(program)
cpu.run()

print(cpu.memory)
print(cpu.memory[100])