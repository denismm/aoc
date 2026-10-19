from typing import Optional, Any
from collections.abc import Iterable, Iterator
from collections import Counter
import dataclasses

Program = Counter[int]

verbose: bool = False

def read_program(filename: str) -> Program:
    with open(filename, 'r') as f:
        instructions: list[int] = [int(s) for s in f.read().rstrip().split(',')]
    program: Program = Counter({i: x for (i, x) in enumerate(instructions)})
    if verbose:
        print(f"{instructions=}")
        print(f"{program=}")
    return program

Operation = tuple[str, int]
# int is number of steps so parameters + 1
opcodes: dict[int, Operation] = {
    1: ("+", 4),
    2: ("*", 4),
    3: ("in", 2),
    4: ("out", 2),
    5: ("jump-if-true", 3),
    6: ("jump-if-false", 3),
    7: ("<", 4),
    8: ("=", 4),
    9: ("rel-adjust", 2),
    99: ("halt", 1),
}

class IntCodeComputer:
    memory: Program
    input_source: Iterator[int]
    name: str
    seen: list[int]
    sent: list[int]

    def __init__(self, start_memory: Program, input_source: Iterable[int], name: Any = None, debug: bool = False) -> None:
        self.memory = Counter(start_memory)
        self.input_source = iter(input_source)
        self.name = str(name)
        self.seen = []
        self.sent = []
        self.relative_base = 0
        self.debug = debug

    def run(self) -> Iterable[int]:
        ip = 0

        parameters: list[int] = []
        modes: list[str] = []

        def get_value(position: int) -> int:
            param = parameters[position]
            mode = modes[position]
            if mode == '1':
                return param
            elif mode == '2':
                target = self.relative_base + param
                if target < 0:
                    raise ValueError(f"attempt to read negative address {target}")
                return self.memory[target]
            elif mode == '0':
                if param < 0:
                    raise ValueError(f"attempt to read negative address {param}")
                return self.memory[param]
            else:
                raise ValueError(f"unknown mode {mode}")

        def set_value(position: int, value: int) -> None:
            param = parameters[position]
            mode = modes[position]
            if mode == '1':
                raise ValueError("can't write in absolute mode")
            elif mode == '2':
                target = self.relative_base + param
                if target < 0:
                    raise ValueError(f"attempt to read negative address {target}")
                self.memory[target] = value
            elif mode == '0':
                if param < 0:
                    raise ValueError(f"attempt to read negative address {param}")
                self.memory[param] = value
            else:
                raise ValueError(f"unknown mode {mode}")

        while True:
            raw_instruction: int = self.memory[ip]
            mode_int: int = raw_instruction // 100
            instruction: int = raw_instruction % 100
            operation: Operation = opcodes[instruction]
            (action, step) = operation
            modes = list(reversed(str(mode_int)))
            parameters.clear()
            for i in range(1, step):
                parameters.append( self.memory[ ip+i ] )
            if self.debug:
                print(f"{self.name} ({ip}): {action=} {modes=} {parameters=} {self.relative_base=}")
            if len(modes) < len(parameters):
                modes += ("0") * (len(parameters) - len(modes))
            if action == 'halt':
                if self.debug:
                    print(f"{self.name} got halt")
                break
            elif action in {"*", "+"}:
                a = get_value(0)
                b = get_value(1)
                if action == '+':
                    out = a + b
                elif action == '*':
                    out = a * b
                else:
                    raise ValueError(f"unknown opcode at {ip=} {action=}")
                set_value(2, out)
            elif action == 'in':
                data = next(self.input_source)
                self.seen.append(data)
                set_value(0, data)
            elif action == 'out':
                data = get_value(0)
                self.sent.append(data)
                yield (data)
            elif action in {"<", "="}:
                a = get_value(0)
                b = get_value(1)
                result: bool
                if action == "<":
                    result = a < b
                elif action == "=":
                    result = a == b
                set_value(2, int(result))
            elif action.startswith("jump-if"):
                test = bool(get_value(0))
                if action == 'jump-if-false':
                    test = not test
                if test:
                    ip = get_value(1)
                    if ip < 0:
                        raise ValueError(f"jump to negative address {ip}")
                    # skip increment
                    continue
            elif action == 'rel-adjust':
                a = get_value(0)
                self.relative_base += a
            else:
                raise ValueError(f"unknown opcode at {ip=} {action=}")
            ip += step
        # print(f"{self.name} halted")

def run_program(start_memory: Program, input_queue: Optional[list[int]] = None) -> tuple[Program, list[int]]:
    if input_queue is None:
        input_queue = []
    computer = IntCodeComputer(start_memory, input_queue)
    output_queue = list(computer.run())
    return computer.memory, output_queue
