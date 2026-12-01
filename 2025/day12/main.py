import numpy as np
import scipy.signal

def main():
    with open('input.txt') as f:
        data = f.read()

    data = data.split('\n\n')
    presents = [line.split('\n') for line in data[:-1]]
    presents = {
        int(present[0][:-1]): np.equal(
            np.array(list(map(list, present[1:]))),
            '#'
        ).astype(int)
        for present in presents
    }

    regions = [line.split(' ') for line in data[-1].split('\n')]
    regions = [
        (tuple(map(int, region[0][:-1].split('x'))), list(map(int, region[1:])))
        for region in regions
    ]

    def rotate(present, k=1):
        return np.rot90(present, k)

    def flip(present):
        return np.flip(present)

    present_orientations = {
        i: [
            present, rotate(present), rotate(present, 2), rotate(present, 3),
            flip(present), rotate(flip(present)), rotate(flip(present), 2), rotate(flip(present), 3),
        ]
        for i, present in presents.items()
    }

    def place_present_in_grid(grid, present, coord):
        grid = grid.copy()
        grid[
            slice(coord[0], coord[0] + present.shape[0]),
            slice(coord[1], coord[1] + present.shape[1])
        ] += present
        return grid

    def solvable(grid, present_requirements):
        if not present_requirements:
            return True

        present_id = present_requirements.pop()

        for present in present_orientations[present_id]:
            # Find places where b can go.
            allowed = scipy.signal.correlate2d(grid, present, mode='valid')

            # Get these locations as (row, col) pairs.
            coords = np.stack(np.where(allowed == 0)).T

            for coord in coords:
                possible_grid = place_present_in_grid(grid, present, coord)
                if solvable(possible_grid, present_requirements.copy()):
                    return True
        else:
            return False

    solvable_count = 0
    for (x, y), present_requirements in sorted(regions, key=lambda x: sum(x[1])):
        grid = np.zeros((x, y))

        present_requirements = [
            i
            for i, nr in enumerate(present_requirements)
            for _ in range(nr)
        ]

        if x*y < sum(presents[present_id].sum() for present_id in present_requirements):
            print(f'[{solvable_count}] {(x, y)} UNSOLVABLE AREA')
            continue

        if solvable(grid, present_requirements):
            solvable_count += 1
            print(f'[{solvable_count}] {(x, y)} SOLVED')
        else:
            print(f'[{solvable_count}] {(x, y)} NO SOLUTION FOUND')

    print(solvable_count)

    # print(rotate(presents[0]))
    # print(flip(presents[0]))
    # print(rotate(rotate(flip(presents[0]))))

    # print(presents)
    # print(regions)

if __name__ == '__main__':
    main()
