# Number Base Converter

A Python and Tkinter application that converts numbers between binary, octal, decimal and hexadecimal, and shows every step of the calculation.

It was made to help students learn number systems, so the conversions are written by hand instead of using `int(number, base)`.

![Screenshot](docs/screenshot.png)

## Features

- Converts integers, fractions and negative numbers between the four bases.
- Calculator: add, subtract, multiply and divide two numbers written in different bases, with the result in any base.
- Shows the steps of each conversion, not only the answer.
- Shows the IEEE 754 single-precision representation.
- Reports invalid input and division by zero.

## Run

You need Python 3 with Tkinter, which is included in the Windows and macOS installers.

```sh
python main.py
```

## Example

`1011.1` (binary) + `A.F` (hexadecimal):

```
1011.1 = 11.5
A.F    = 10.9375
11.5 + 10.9375 = 22.4375
```

## About this version

`main.py` is the English version, with a corrected IEEE 754 conversion. `main.exe` and `README.docx` are the original files, in Portuguese.

## Team

- **Developers:** Leticia Veran, Emanuela and Gabrielli
- **Manager:** Valentina Ragnini

UFSC Araranguá, Computer Engineering
