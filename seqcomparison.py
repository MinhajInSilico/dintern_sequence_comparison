# DNA sequence comparison

# check bases and length of sequence
def is_valid(seq):
    return 20 <= len(seq) <=50 and set(seq) <= set ("ATGC")

# compare two sequences position by position
def compare(seq1, seq2):
    matches =  0
    markers = ""
    mismatch_positions = []

    for i in range(len(seq1)):
        if seq1[i] == seq2[i]:
            matches += 1
            markers += "|"
        else:
            markers += "."
            mismatch_positions.append(i+1)  #count from 1

    return matches, markers, mismatch_positions

# show results for one pair
def show_results(seq1, seq2):
    seq1 = seq1.upper()
    seq2 = seq2.upper()

    if not is_valid(seq1) or not is_valid(seq2):
        print("Invalid input.Use only A, T, G, C with 20-50 bases.")
        return
    if len(seq1) != len(seq2):
        print("Invalid input. Both sequences must be the same length.")
        return

    matches, markers, mismatch_positions = compare(seq1, seq2)
    identity = matches / len(seq1) * 100

    print(f"Sequence 1: {seq1}")
    print(f"Markers:    {markers}")
    print("Length:", len(seq1))
    print(f"Matches: {matches}")
    print(f"Identity: {identity:.2f}%")
    print(f"Mismatches: {len(mismatch_positions)}")
    print(f"Mismatch positions: {mismatch_positions}")
    print(f"Percentage identity: {identity:.2f}%")

# test with three pairs of sequences
for number in range(1, 4):
    print(f"\nPair {number}:")
    seq1 = input("Enter sequence 1: ").strip()
    seq2 = input("Enter sequence 2: ").strip()
    show_results(seq1, seq2)

