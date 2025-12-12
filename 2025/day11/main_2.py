from functools import cache

def main():
    with open('input.txt') as f:
        data = f.read()

    data = [row.split(': ') for row in data.splitlines()]
    connections = {row[0]: row[1].split(' ') for row in data}

    @cache
    def count_paths(node, dac, fft):
        if node == 'out':
            return dac and fft

        if node == 'dac':
            dac = True
        elif node == 'fft':
            fft = True

        return sum(
            count_paths(n, dac, fft)
            for n in connections[node]
        )

    print(count_paths('svr', False, False))

if __name__ == '__main__':
    main()
