import numpy as np

class CPU:
    def __init__(self):

        self.registers = np.zeros(8, dtype=np.uint16)
        self.float_registers = np.zeros(8, dtype=np.float64)

        self.memory = [0] * 256

        self.pc = 0
        self.running = True

        self.instructions = {
            "LOAD": self.load,
            "ADD": self.add,
            "SUBTRACT": self.sub,
            "MULTIPLY": self.mul,
            "DIVIDE": self.div,
            "POWER": self.pow,
            "FADD": self.fadd,
            "FLOAD": self.fload,
            "FSUBTRACT": self.fsub,
            "FMULTIPLY": self.fmul,
            "FDIVIDE": self.fdiv,
            "FPOWER": self.fpow,
            "STASH": self.stash,
            "FSTASH": self.fstash,
            "JMP": self.jmp,
            "SYBAU": self.sybau,
        }

    def load_program(self, program):
        for address, instruction in enumerate(program):
            self.memory[address] = instruction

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

    def pow(self, instruction):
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
        self.memory[addr] = self.registers[reg]

    def fstash(self, instruction):
        freg, addr = instruction[1], instruction[2]
        self.memory[addr] = self.float_registers[freg]

    def jmp(self, instruction):
        self.pc = instruction[1]
    
    def sybau(self, instruction):
        self.running = False


    def step(self):

        instruction = self.memory[self.pc]
        opcode = instruction[0]

        handler = self.instructions.get(opcode)

        if handler:
            handler(instruction)
        else:
            raise ValueError(f"Dawg {opcode} doesn't exist")

        if opcode != "JMP":
            self.pc += 1


    def run(self):
        while self.running:
            self.step()
