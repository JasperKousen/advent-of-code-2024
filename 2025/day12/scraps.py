def rotate(present):
    rotated_present = []
    for col_nr in range(len(present[0])):
        rotated_present.append(
            ''.join(
                present[row_nr][col_nr]
                for row_nr in reversed(range(len(present)))
            )
        )
    return rotated_present


def flip(present):
    return list(reversed(present))