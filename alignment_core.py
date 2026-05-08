# alignment_core.py

def build_global_matrix(seqA, seqB, match, mismatch, gap):
    lenA, lenB = len(seqA), len(seqB)

    score_grid = [[0 for _ in range(lenB + 1)] for _ in range(lenA + 1)]

    # initialize first row and column
    for i in range(lenA + 1):
        score_grid[i][0] = i * gap
    for j in range(lenB + 1):
        score_grid[0][j] = j * gap

    # fill matrix
    for i in range(1, lenA + 1):
        for j in range(1, lenB + 1):

            char_match = match if seqA[i - 1] == seqB[j - 1] else mismatch

            diag = score_grid[i - 1][j - 1] + char_match
            up = score_grid[i - 1][j] + gap
            left = score_grid[i][j - 1] + gap

            score_grid[i][j] = max(diag, up, left)

    return score_grid


def build_local_matrix(seqA, seqB, match, mismatch, gap):
    lenA, lenB = len(seqA), len(seqB)

    score_grid = [[0 for _ in range(lenB + 1)] for _ in range(lenA + 1)]

    max_score = 0

    for i in range(1, lenA + 1):
        for j in range(1, lenB + 1):

            char_match = match if seqA[i - 1] == seqB[j - 1] else mismatch

            diag = score_grid[i - 1][j - 1] + char_match
            up = score_grid[i - 1][j] + gap
            left = score_grid[i][j - 1] + gap

            score_grid[i][j] = max(0, diag, up, left)

            if score_grid[i][j] > max_score:
                max_score = score_grid[i][j]

    return score_grid, max_score