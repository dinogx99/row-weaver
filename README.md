# <img src="assets/readme/icon.svg" width="36" alt="Row Weaver icon"> Row Weaver

Turn unordered OCR cells into a rectangular JSON table using their center coordinates. No spreadsheet dependency is required.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/readme/hero.svg">
  <img src="assets/readme/hero.gif" width="100%" alt="Four OCR cell centers become two ordered rows, Item and Count above Ink and 3.">
</picture>

## Rebuild the sample table

With Python 3.11+, run the included [four-cell sample](sample.json).

~~~sh
python main.py sample.json --tolerance 12
~~~

~~~json
[["Item", "Count"], ["Ink", "3"]]
~~~

## Choose a row tolerance

Each input object needs `text` and numeric center coordinates `x` and `y`. Coordinates increase to the right and down. The sample places the two header cells at heights 10 and 11. With a tolerance of 12, they stay together. The next cell at 32 starts a new row.

1. Sort by height. Start a new row when the distance from the current row’s first box reaches the tolerance.
2. Order cells in each row from left to right.
3. Pad shorter rows with trailing empty strings.

Use the same units for coordinates and tolerance. Lower the threshold if neighboring rows merge. Raise it if uneven baselines split a row.

Supply one cropped table of recognized cells at a time. Missing interior cells and merged columns cannot be inferred.

[Static banner](assets/readme/hero.svg)
