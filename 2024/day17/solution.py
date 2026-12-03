from copy import deepcopy


with open("input.txt") as f:
    registers_raw, program_raw = f.read().split("\n\n")
    registers = {}

    for register in registers_raw.split("\n"):
        _, name, value = register.split(" ")
        registers[name[:-1]] = int(value)

    program = list(
        map(
            int,
            program_raw[len("Program: ") :].split(","),
        )
    )


def compute(register: dict[str, int], opcodes: list[int]) -> list[int]:
    output = []

    instruction_pointer = 0

    def get_combo_value(operand):
        if operand == 4:
            return register["A"]
        elif operand == 5:
            return register["B"]
        elif operand == 6:
            return register["C"]
        else:
            return operand

    while instruction_pointer < len(opcodes):
        opcode = opcodes[instruction_pointer]
        operand = opcodes[instruction_pointer + 1]

        if opcode == 0:  # adv
            register["A"] = register["A"] // (2 ** get_combo_value(operand))
        elif opcode == 1:  # bxl
            register["B"] = register["B"] ^ operand
        elif opcode == 2:  # bst
            register["B"] = get_combo_value(operand) % 8
        elif opcode == 3:  # jnz
            if register["A"] != 0:
                instruction_pointer = operand
                continue
        elif opcode == 4:  # bxc
            register["B"] = register["B"] ^ register["C"]
        elif opcode == 5:  # out
            output.append(get_combo_value(operand) % 8)
        elif opcode == 6:  # bdv
            register["B"] = register["A"] // (2 ** get_combo_value(operand))
        elif opcode == 7:  # cdv
            register["C"] = register["A"] // (2 ** get_combo_value(operand))

        instruction_pointer += 2

    return output


def part1() -> str:
    register = deepcopy(registers)
    opcodes = deepcopy(program)

    output = compute(register, opcodes)
    return ",".join(map(str, output))


def part2() -> int:
    register = deepcopy(registers)
    opcodes = deepcopy(program)

    valid = [0]
    for length in range(1, len(opcodes) + 1):
        next_valid = []

        for num in valid:
            for offset in range(8):
                new_num = 8 * num + offset
                register["A"] = new_num

                if compute(register, opcodes) == opcodes[-length:]:
                    next_valid.append(new_num)

        valid = next_valid

    return min(valid)


print(f"Part 1:\n{part1()}")
print(f"Part 2:\n{part2()}")
