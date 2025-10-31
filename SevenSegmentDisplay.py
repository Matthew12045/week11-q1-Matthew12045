'''
problem README.md
'''

# Student do quiz here below
# do not change the function name
# do not change the function input

def SevenSegmentDisplay(x):
    mid = [1, 2]
    segments = {
        "range": {
            # x = [line, column]
            "a": [0, mid],
            "b": [1, 3],
            "c": [2, 3],
            "d": [2, mid],
            "e": [2, 0],
            "f": [1, 0],
            "g": [1, mid]
        },
        "char": {
            "a": "_",
            "b": "|",
            "c": "|",
            "d": "_",
            "e": "|",
            "f": "|",
            "g": "_"
        }
    }
    sequence = {
        "0":"abcdef",
        "1":"bc",
        "2":"acdeg",
        "3":"abcdg",
        "4":"bcfg",
        "5":"acdfg",
        "6":"acdefg",
        "7":"abc",
        "8":"abcdefg",
        "9":"abcdfg"
    }

    def genCha(x):
        grid = [["." for i in range(4)] for i in range(3)]

        for char in sequence[x]:
            row = segments["range"][char][0]
            col = segments["range"][char][1]
            if isinstance(col, list):
                for c in col:
                    grid[row][c] = segments["char"][char]
            else:
                grid[row][col] = segments["char"][char]
        return grid

    if not isinstance(x, int):
        x = 0
    if x < 0:
        x = 0
    x = str(x)
    res = genCha(x[0])
    for i in range(1, len(x)):
        for j in range(3):
            res[j].extend(genCha(x[i])[j])
    return "\n".join(["".join(row) for row in res])



print(SevenSegmentDisplay(99))