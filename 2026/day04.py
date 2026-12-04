from solver import Solver

class Day04Solver(Solver):

    def parse_input(self, lines):
        return [[None if char == "?" else char for char in list(line.rstrip())] for line in lines]

    def is_barcode_repeated_sequence(self, barcode, sequence):

        for offset in range(0, len(barcode), len(sequence)):

            barcode_chunk = barcode[offset:offset+len(sequence)]

            sequence = [sequence[i] or barcode_chunk[i] for i in range(0, len(barcode_chunk))]

            sequence_chunk = sequence[:len(barcode_chunk)]
            barcode_chunk = [barcode_chunk[i] or sequence_chunk[i] for i in range(0, len(barcode_chunk))]

            if not barcode_chunk == sequence_chunk:
                return False

        return True

    def get_shortest_repeating_sequence(self, barcode):

        sequences = [barcode[0:i] for i in range(1, len(barcode) + 1)]

        for sequence in sequences:
            if self.is_barcode_repeated_sequence(barcode, sequence):
                return len(sequence)

    def part1(self, barcodes):

        return sum([self.get_shortest_repeating_sequence(barcode) for barcode in barcodes])

    def part2(self, nested_barcodes):

        barcodes = [[char for barcode in nested_barcodes for char in barcode]]

        return self.part1(barcodes)

if __name__ == "__main__":
    Day04Solver().run("resources/day04.txt")
