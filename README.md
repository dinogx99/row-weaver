# Row Weaver

Turn unordered OCR text boxes into a rectangular JSON table without a spreadsheet dependency.

## Quick start

Use Python 3.11+ in a fresh virtual environment. Run these commands from the project directory.

~~~sh
python main.py sample.json --tolerance 12
~~~

The sample yields **[["Item", "Count"], ["Ink", "3"]]**. Each object needs text and numeric center coordinates x and y, increasing rightward and downward.

The algorithm sorts by height, starts a row when the vertical distance from the first box reaches the tolerance, then orders each row left to right. Short rows get trailing empty strings.

Use one cropped table per input. Adjust the tolerance in the same units as the coordinates. This postprocessor expects recognized cells. It cannot infer missing interior cells or merged columns.
