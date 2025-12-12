def main():
    with open('input.txt') as f:
        data = f.read()

    data = [row.split(': ') for row in data.splitlines()]
    connections = {row[0]: row[1].split(' ') for row in data}

    visited = set()

    def count_paths(node):
        if node == 'out':
            return 1

        if node in visited:
            raise ValueError(f'{node} already visited')

        visited.add(node)
        return sum(
            count_paths(n) for n in connections[node]
        )

    print(count_paths('svr'))

if __name__ == '__main__':
    main()
