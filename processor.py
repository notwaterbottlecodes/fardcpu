import numpy as np

class CPU:
    def __init__(self):

        self.registers = np.zeros(8, dtype=np.uint64)
        self.float_registers = np.zeros(8, dtype=np.float16)

        self.program = []
        self.memory = [0] * 256

        self.pc = 0
        self.running = True

        self.instructions = {
            "LOAD": self.load,
            "ADD": self.add,
            "SUBTRACT": self.sub,
            "MULTIPLY": self.mul,
            "DIVIDE": self.div,
            "POWER": self.power,
            "FADD": self.fadd,
            "FLOAD": self.fload,
            "FSUBTRACT": self.fsub,
            "FMULTIPLY": self.fmul,
            "FDIVIDE": self.fdiv,
            "FPOWER": self.fpow,
            "STASH": self.stash,
            "FSTASH": self.fstash,
            "MOV": self.mov,
            "JMP": self.jmp,
            "JNZ": self.jnz,
            "SYBAU": self.sybau,
        }

    def load_program(self, program):
        self.program = program

    def load(self, instruction):
        reg, val = instruction[1], instruction[2]
        self.registers[reg] = val
    
    def add(self, instruction):
        dest, r1, r2 = instruction[1], instruction[2], instruction[3]
        self.registers[dest] = (self.registers[r1] + self.registers[r2])
    
    def sub(self, instruction):
        dest, r1, r2 = instruction[1], instruction[2], instruction[3]
        self.registers[dest] = (self.registers[r1] - self.registers[r2])
    
    def mul(self, instruction):
        dest, r1, r2 = instruction[1], instruction[2], instruction[3]
        self.registers[dest] = (self.registers[r1] * self.registers[r2])

    def div(self, instruction):
        dest, r1, r2 = instruction[1], instruction[2], instruction[3]
        self.registers[dest] = (self.registers[r1] / self.registers[r2])

    def power(self, instruction):
        dest, r1, r2 = instruction[1], instruction[2], instruction[3]
        self.registers[dest] = (self.registers[r1] ** self.registers[r2])

    def fload(self, instruction):
        freg, val = instruction[1], instruction[2]
        self.float_registers[freg] = float(val)
    
    def fadd(self, instruction):
        dest, r1, r2 = instruction[1], instruction[2], instruction[3]
        self.float_registers[dest] = (self.float_registers[r1] + self.float_registers[r2])
    
    def fsub(self, instruction):
        dest, r1, r2 = instruction[1], instruction[2], instruction[3]
        self.float_registers[dest] = (self.float_registers[r1] - self.float_registers[r2])
    
    def fmul(self, instruction):
        dest, r1, r2 = instruction[1], instruction[2], instruction[3]
        self.float_registers[dest] = (self.float_registers[r1] * self.float_registers[r2])

    def fdiv(self, instruction):
        dest, r1, r2 = instruction[1], instruction[2], instruction[3]
        self.float_registers[dest] = (self.float_registers[r1] / self.float_registers[r2])

    def fpow(self, instruction):
        dest, r1, r2 = instruction[1], instruction[2], instruction[3]
        self.float_registers[dest] = (self.float_registers[r1] ** self.float_registers[r2])

    def stash(self, instruction):
        reg, addr = instruction[1], instruction[2]
        val = self.registers[reg]
        if addr == 255:
            print(val)
        elif addr == 254:
            print(chr(val), end="")
        else:
            self.memory[addr] = val

    def fstash(self, instruction):
        freg, addr = instruction[1], instruction[2]
        self.memory[addr] = self.float_registers[freg]

    def mov(self, instruction):
        dest, src = instruction[1], instruction[2]
        self.registers[dest] = self.registers[src]

    def jmp(self, instruction):
        self.pc = instruction[1]

    def jnz(self, instruction):
        reg, target = instruction[1], instruction[2]
        if self.registers[reg] != 0:
            self.pc = target
    
    def sybau(self, instruction):
        self.running = False

    


    def step(self):

        instruction = self.program[self.pc]
        opcode = instruction[0]
        self.pc += 1

        handler = self.instructions.get(opcode)
        if handler:
            handler(instruction)
        else:
            raise ValueError(f"Dawg {opcode} doesn't exist")


    def run(self):
        while self.running:
            self.step()
