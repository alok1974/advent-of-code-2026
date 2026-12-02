import math
from pathlib import Path

DEFAULT_INPUT_PATH = Path(__file__).parent / "input.txt"


def parse_input(path: Path) -> list[int]:
    text = path.read_text(encoding="utf-8")
    return [int(line) for line in text.splitlines() if line.strip()]


def _find_common(data: list[int]) -> list[tuple[int, int]]:
    id_count: dict[int, int] = {}
    for id in data:
        if id in id_count:
            id_count[id] += 1
        else:
            id_count[id] = 1

    return list(id_count.items())


def _find_top_three_common(data: dict[int, int]) -> list[int, int, int]:
    return [x[0] for x in sorted(data, key=lambda x: x[1], reverse=True)][:3]


def _find_bottom_three_common(data: dict[int, int]) -> list[int, int, int]:
    return [x[0] for x in sorted(data, key=lambda x: x[1])][:3]


def __main__():
    data = parse_input(path=DEFAULT_INPUT_PATH)
    common_ids = _find_common(data=data)
    top_three = _find_top_three_common(data=common_ids)
    bottom_three = _find_bottom_three_common(data=common_ids)

    with open(Path(__file__).parent / "output_1.txt", 'w') as fd:
        fd.write(
            str(math.prod(top_three))
        )

    with open(Path(__file__).parent / "output_2.txt", 'w') as fd:
        fd.write(
            str(math.prod(bottom_three))
        )


if __name__ == '__main__':
    __main__()
