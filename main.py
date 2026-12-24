import argparse
import json
from pathlib import Path


def group_rows(text_blocks, tolerance=20):
    if tolerance <= 0:
        raise ValueError("Tolerance must be positive")
    if not text_blocks:
        return []
    # Sort by y-coordinate to identify rows
    text_blocks = sorted(text_blocks, key=lambda x: x['y'])

    # Group into rows based on y-coordinate proximity
    rows = []
    current_row = []
    current_y = text_blocks[0]['y']

    for block in text_blocks:
        if abs(block['y'] - current_y) < tolerance:  # Same row threshold
            current_row.append(block)
        else:
            if current_row:
                # Sort current row by x-coordinate
                current_row.sort(key=lambda x: x['x'])
                rows.append([block['text'] for block in current_row])
            current_row = [block]
            current_y = block['y']

    # Add the last row
    if current_row:
        current_row.sort(key=lambda x: x['x'])
        rows.append([block['text'] for block in current_row])

    if not rows:
        return []

    # Ensure all rows have the same number of columns
    max_cols = max(len(row) for row in rows)
    for row in rows:
        while len(row) < max_cols:
            row.append('')

    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Reassemble OCR cells into rows")
    parser.add_argument("input", type=Path)
    parser.add_argument("--tolerance", type=float, default=20)
    args = parser.parse_args()
    blocks = json.loads(args.input.read_text(encoding="utf-8"))
    print(json.dumps(group_rows(blocks, args.tolerance), indent=2))
