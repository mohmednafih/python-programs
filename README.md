# Python Programs

A collection of beginner-friendly Python 3 exercises organized by topic. The programs cover basic syntax, number problems, data structures, and small exercises that read and write files.

## Getting started

Install Python 3, then clone the repository and run an exercise from a terminal:

```sh
git clone https://github.com/mohmednafih/python-programs.git
cd python-programs
python "flow control/looping/for loop/p29 fibonacci series.py"
```

Enter the number of Fibonacci terms to print when prompted. On Windows, you can also use `py` in place of `python` if you have the Python launcher.

Some file-handling exercises open files using relative paths. Run those scripts from the `file handling` directory so they can find the included sample files:

```sh
cd "file handling"
python "p2 numbers.py"
```

## Topics

| Folder | What to practice |
| --- | --- |
| [`identifiers`](identifiers/), [`operators`](operators/), [`input_output_functions`](input_output_functions/) | Variables, operators, and console input and output |
| [`flow control`](flow%20control/) | Conditionals, `for` and `while` loops, pattern printing, and number problems |
| [`collections`](collections/), [`set`](set/) | Lists, tuples, dictionaries, sets, and basic searching |
| [`functions`](functions/), [`functional programming`](functional%20programming/) | Functions, modules, lambdas, `map`, `filter`, and list comprehensions |
| [`file handling`](file%20handling/) | Reading, writing, and copying files |
| [`oops`](oops/) | Classes and objects |
| [`practice python`](practice%20python/), [`1 PYTHON PRACTICE`](1%20PYTHON%20PRACTICE/) | Mixed exercises on strings, numbers, patterns, and more |

Both examples in Getting started use only the Python standard library. The [`sentiment_project.py.py`](1%20PYTHON%20PRACTICE/sentiment_project.py.py) example makes an HTTP request and needs the `requests` package (`python -m pip install requests`) and a product URL in place of the placeholder.
