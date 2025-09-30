def read_program(path: str) -> str:
        programm_file = open(path, "r")
        programm_file_data = programm_file.read()
        programm_file.close()
        return programm_file_data

def parse_line(line: str) -> str:
        out = ""
        for char, peek in zip(line, line[1:] + "\0"):
                if peek == "\0": peek = None
                if char == ';' and peek == ';': return out.strip()
                out += char
        
        return out.strip()

def run(program: list[str]) -> None:
        stack = []
        for command in program:
                if not command: continue
                args = command.split(maxsplit=1)
                op = args[0]

                if op == "PUSHI":
                        stack.append(int(args[1]))
                elif op == "PUSHS":
                        val = args[1].strip()
                        if val.startswith('"') and val.endswith('"'):
                                val = val[1:-1]
                        stack.append(val)
                elif op == "POP":
                        stack.pop()
                elif op == "ADD":
                        stack.append(int(stack.pop()) + int(stack.pop()))
                elif op == "PRINTLN":
                        print(stack[-1])

def parse_program(raw_program: str) -> list[str]:
        parsed_program: list[str] = []

        program_lines: list[str] = raw_program.splitlines()

        for line in program_lines:
                parsed_program.append(
                        parse_line(line)
                )

        return parsed_program

def main() -> None:
        program: str = read_program("./example.sl")
        parsed = parse_program(program)
        run(parsed)


if __name__ == "__main__":
        main()