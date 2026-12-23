import struct
import tkinter as tk
from fractions import Fraction


def parse_decimal(value):
    """
    Accepts a decimal number or a fraction such as '3/4' and returns a float.
    """
    try:
        if "/" in value:
            return float(Fraction(value))
        else:
            return float(value)
    except ValueError:
        raise ValueError(f"Invalid decimal number: {value}")

# === Conversion functions ===

# Decimal to binary, with the signed representations
def decimal_to_binary(num):

    steps = []

    try:
        num = float(num)
    except ValueError:
        return "Error: invalid number!", ["Error: please enter a valid number."]

    negative = num < 0
    integer = int(abs(num))
    frac = abs(num) - integer

    # Integer part, by repeated division
    integer_bin = ''
    temp = integer
    steps.append("\nConverting the integer part:")
    while temp > 0:
        remainder = temp % 2
        integer_bin = str(remainder) + integer_bin
        steps.append(f"{temp} ÷ 2 = {temp // 2} (remainder = {remainder}) -> partial binary: {integer_bin}")
        temp //= 2


    if integer == 0:
        integer_bin = '0'
        steps.append(f"Integer part 0: {integer_bin}")

    # Fractional part, by repeated multiplication
    fraction_bin = ''
    fraction = frac
    count = 0
    steps.append("\nConverting the fractional part:")
    while fraction > 0 and count < 10:  # at most 10 digits
        fraction *= 2
        bit = int(fraction)
        fraction_bin += str(bit)
        steps.append(f"{fraction/2} * 2 = {fraction} bit = {bit} -> partial binary: {fraction_bin}")
        fraction -= bit
        count += 1

    # Plain binary
    if fraction_bin:
        plain_binary = integer_bin + '.' + fraction_bin
    else:
        plain_binary = integer_bin

    if negative:
        plain_binary = '-' + plain_binary
    steps.append(f"\nPlain binary: {plain_binary}")

    # ---------- Sign and magnitude ----------
    if negative:
        sign_magnitude = '1' + integer_bin + '.' + fraction_bin
    else:
        sign_magnitude = '0' + integer_bin + '.' + fraction_bin

    steps.append(f"Sign and magnitude (the first bit is the sign): {sign_magnitude}")

    # ---------- One's complement ----------
    if negative:
        digits = integer_bin + fraction_bin
        inverted = ''.join('1' if b == '0' else '0' for b in digits)

        # Put the point back
        if fraction_bin:
            point = len(integer_bin)
            ones_complement = inverted[:point] + '.' + inverted[point:]
        else:
            ones_complement = inverted

        ones_complement = '1' + ones_complement  # sign bit
    else:
        ones_complement = '0' + plain_binary.replace('-', '')

    steps.append(f"One's complement (inverts the digits of negative numbers): {ones_complement}")

    # ---------- Two's complement ----------
    if negative:
        # One's complement plus 1 (without the point)
        ones_digits = inverted
        total = int(ones_digits, 2) + 1
        twos_digits = bin(total)[2:].zfill(len(ones_digits))

        # Put the point back
        if fraction_bin:
            twos_complement = twos_digits[:point] + '.' + twos_digits[point:]
        else:
            twos_complement = twos_digits

        twos_complement = '1' + twos_complement
    else:
        twos_complement = ones_complement

    steps.append(f"Two's complement (inverts the digits and adds 1 for negative numbers): {twos_complement}")

     # ---------- IEEE 754 ----------

    steps.append("\nFloating-point representation (IEEE 754):")

    # Python packs the value as a 32-bit float, already rounded to 23 mantissa bits
    packed = struct.unpack(">I", struct.pack(">f", num))[0]
    bits = f"{packed:032b}"
    sign_bit, exponent_bits, mantissa = bits[0], bits[1:9], bits[9:]

    steps.append(f"Sign bit: {sign_bit}")
    if num == 0:
        steps.append(f"Exponent: {exponent_bits} (zero is a special case, all bits are 0)")
    else:
        exponent = int(exponent_bits, 2)
        steps.append(f"Exponent (shift + 127): {exponent - 127} + 127 = {exponent} -> {exponent_bits}")
    steps.append(f"Mantissa (23 bits): {mantissa}")
    steps.append(f"Floating point (IEEE 754): {sign_bit} {exponent_bits} {mantissa}")

    result = plain_binary


    return result, steps

# Binary to decimal (accepts fractions and negative numbers)
def binary_to_decimal(bin_str):
    steps = [f"Converting binary {bin_str} to decimal:\n"]

    # Only 0s and 1s, with an optional '-' and point
    if any(bit not in '01' for bit in bin_str.replace('.', '').replace('-', '')):
        return "Error: invalid binary number!", ["Error: a binary number can only have the digits 0 and 1."]

    # Sign
    negative = bin_str.startswith('-')
    if negative:
        bin_str = bin_str[1:]  # drop the sign for the conversion

    if '.' in bin_str:
        integer, frac = bin_str.split('.')
    else:
        integer, frac = bin_str, ''

    num = 0
    # Integer part
    steps.append("Converting the integer part to decimal:")
    for i, bit in enumerate(reversed(integer)):
        if bit == '1':
            value = 2 ** i
            num += value
            steps.append(f"1 * 2^{i} = {value}, partial sum = {num}")
        else:
            steps.append(f"0 * 2^{i} = 0, partial sum = {num}")

    # Fractional part
    steps.append("\nConverting the fractional part to decimal:")
    for i, bit in enumerate(frac):
        if bit == '1':
            value = 2 ** -(i + 1)
            num += value
            steps.append(f"Fractional part: 1 * 2^-{i + 1} = {value}, partial sum = {num}")
        else:
            steps.append(f"Fractional part: 0 * 2^-{i + 1} = 0, partial sum = {num}")

    if negative:
        num = -num
        steps.append("\nThe original number was negative, so the result gets a '-' sign.")

    steps.append(f"\nFinal result in decimal: {num}\n")
    return str(num), steps

# Decimal to octal (accepts fractions)
def decimal_to_octal(num):
    steps = []
    try:
        num = float(num)
    except ValueError:
        return "Error: invalid number!", ["Error: please enter a valid number."]

    sign = '-' if num < 0 else ''
    integer = int(abs(num))
    frac = abs(num) - integer

    steps.append(f"Number read: {num}")
    steps.append(f"Sign: {'negative' if sign else 'positive'}")
    steps.append(f"Integer part: {integer}, fractional part: {frac:.10f}")

    # Integer part
    integer_digits = ''
    if integer == 0:
        integer_digits = '0'
        steps.append("The integer part is 0, octal: 0")
    else:
        steps.append("\nConverting the integer part to octal:")
        temp = integer
        while temp > 0:
            remainder = temp % 8
            integer_digits = str(remainder) + integer_digits
            steps.append(f"{temp} ÷ 8 = {temp // 8} (remainder = {remainder}) -> partial octal: {integer_digits}")
            temp //= 8

    # Fractional part
    fraction_digits = ''
    count = 0
    fraction = frac
    if frac != 0:
        steps.append("\nConverting the fractional part:")
    while fraction > 0 and count < 10:
        previous = fraction
        fraction *= 8
        digit = int(fraction)
        fraction_digits += str(digit)
        steps.append(f"{previous} * 8 = {fraction:.10f} -> integer part = {digit}, partial octal: {fraction_digits}")
        fraction -= digit
        count += 1

    octal = integer_digits + ('.' + fraction_digits if fraction_digits else '')
    full_octal = sign + octal
    steps.append(f"\nFinal octal number: {full_octal}")
    return full_octal, steps

# Decimal to hexadecimal (accepts fractions)
def decimal_to_hexadecimal(num):
    steps = []
    try:
        num = float(num)
    except ValueError:
        return "Error: invalid number!", ["Error: please enter a valid number."]

    sign = '-' if num < 0 else ''
    integer = int(abs(num))
    frac = abs(num) - integer
    hex_digits = "0123456789ABCDEF"

    integer_digits = ''
    if integer == 0:
        integer_digits = '0'
        steps.append("Integer part 0 in hexadecimal: 0")
    else:
        temp = integer
        steps.append("\nConverting the integer part to hexadecimal:")
        while temp > 0:
            remainder = temp % 16
            integer_digits = hex_digits[remainder] + integer_digits
            steps.append(f"{temp} ÷ 16 = {temp // 16} (remainder = {remainder}, digit = {hex_digits[remainder]}) -> partial hexadecimal: {integer_digits}")
            temp //= 16

    fraction_digits = ''
    count = 0
    fraction = frac
    if frac != 0:
        steps.append("\nConverting the fractional part:")
    while fraction > 0 and count < 10:
        fraction *= 16
        digit = int(fraction)
        fraction_digits += hex_digits[digit]
        steps.append(f"{fraction/16} * 16 = {fraction}, digit = {hex_digits[digit]}, partial hexadecimal: {fraction_digits}")
        fraction -= digit
        count += 1

    hexadecimal = integer_digits + ('.' + fraction_digits if fraction_digits else '')
    full_hexadecimal = sign + hexadecimal
    steps.append(f"\nFinal hexadecimal number: {full_hexadecimal}")
    return full_hexadecimal, steps

# Octal to decimal
def octal_to_decimal(octal_str):
    steps = [f"Converting octal {octal_str} to decimal:\n"]

    # Sign
    sign = -1 if octal_str.startswith('-') else 1
    octal_str = octal_str.lstrip('-')

    # Integer and fractional parts
    if '.' in octal_str:
        integer, frac = octal_str.split('.')
    else:
        integer, frac = octal_str, ''

    num = 0

    # Integer part
    steps.append("Integer part:")
    for i, digit in enumerate(reversed(integer)):
        value = int(digit) * (8 ** i)
        num += value
        steps.append(f"{digit} * 8^{i} = {value}, partial sum = {num}")

    # Fractional part
    steps.append("\nFractional part:")
    for i, digit in enumerate(frac):
        value = int(digit) * (8 ** -(i + 1))
        num += value
        steps.append(f"{digit} * 8^-{i + 1} = {value}, partial sum = {num}")

    result = sign * num
    steps.append(f"\nFinal result in decimal: {result}")
    return str(result), steps

# Hexadecimal to decimal
def hexadecimal_to_decimal(hexadecimal_str):
    steps = [f"Converting hexadecimal {hexadecimal_str} to decimal:\n"]
    hex_digits = "0123456789ABCDEF"

    # Sign
    sign = -1 if hexadecimal_str.startswith('-') else 1
    hexadecimal_str = hexadecimal_str.lstrip('-').upper()

    # Integer and fractional parts
    if '.' in hexadecimal_str:
        integer, frac = hexadecimal_str.split('.')
    else:
        integer, frac = hexadecimal_str, ''

    num = 0

    # Integer part
    steps.append("Integer part:")
    for i, digit in enumerate(reversed(integer)):
        value = hex_digits.index(digit) * (16 ** i)
        num += value
        steps.append(f"{digit} * 16^{i} = {value}, partial sum = {num}")

    # Fractional part
    steps.append("\nFractional part:")
    for i, digit in enumerate(frac):
        value = hex_digits.index(digit) * (16 ** -(i + 1))
        num += value
        steps.append(f"{digit} * 16^-{i + 1} = {value}, partial sum = {num}")

    result = sign * num
    steps.append(f"\nFinal result in decimal: {result}")
    return str(result), steps

# Conversions that go through decimal
def binary_to_octal(bin_str):
    decimal, steps_decimal = binary_to_decimal(bin_str)
    octal, steps_octal = decimal_to_octal(decimal)
    return octal, steps_decimal + steps_octal[2:]

def binary_to_hexadecimal(bin_str):
    decimal, steps_decimal = binary_to_decimal(bin_str)
    hexadecimal, steps_hexa = decimal_to_hexadecimal(decimal)
    # Keeps every step
    return hexadecimal, steps_decimal + steps_hexa

def octal_to_binary(oct_str):
    decimal, steps_decimal = octal_to_decimal(oct_str)
    binary, steps_bin = decimal_to_binary(decimal)
    return binary, steps_decimal + steps_bin[1:]

def octal_to_hexadecimal(oct_str):
    decimal, steps_decimal = octal_to_decimal(oct_str)
    hexadecimal, steps_hexa = decimal_to_hexadecimal(decimal)
    return hexadecimal, steps_decimal + steps_hexa[1:]

def hexadecimal_to_binary(hexadecimal_str):
    decimal, steps_decimal = hexadecimal_to_decimal(hexadecimal_str)
    binary, steps_bin = decimal_to_binary(decimal)
    return binary, steps_decimal + steps_bin[1:]

def hexadecimal_to_octal(hexadecimal_str):
    decimal, steps_decimal = hexadecimal_to_decimal(hexadecimal_str)
    octal, steps_octal = decimal_to_octal(decimal)
    return octal, steps_decimal + steps_octal[1:]

# Screens
def open_conversion():
    menu_frame.pack_forget()
    calculator_frame.pack_forget()
    conversion_frame.pack(pady=20)

def open_calculator():
    menu_frame.pack_forget()
    conversion_frame.pack_forget()
    calculator_frame.pack(pady=20)

def back_to_menu():
    conversion_frame.pack_forget()
    calculator_frame.pack_forget()
    menu_frame.pack(pady=50)

def convert():
    number = entry.get()
    source = from_option.get()
    target = to_option.get()

    number = number.replace(',', '.')

    # Check a binary input before anything else
    if source == "Binary" and any(bit not in '01' for bit in number.replace('.', '').replace('-', '')):
        result = "Error: invalid binary number!"
        steps = ["Error: a binary number can only have the digits 0 and 1, and an optional '-' sign."]
    elif source == target:
        result = number
        steps = ["Both bases are the same! Result: " + result]
    elif source == "Decimal" and target == "Binary":
        result, steps = decimal_to_binary(number)
    elif source == "Binary" and target == "Decimal":
        result, steps = binary_to_decimal(number)
    elif source == "Decimal" and target == "Octal":
        result, steps = decimal_to_octal(number)
    elif source == "Decimal" and target == "Hexadecimal":
        result, steps = decimal_to_hexadecimal(number)
    elif source == "Octal" and target == "Decimal":
        result, steps = octal_to_decimal(number)
    elif source == "Hexadecimal" and target == "Decimal":
        result, steps = hexadecimal_to_decimal(number)
    elif source == "Binary" and target == "Octal":
        result, steps = binary_to_octal(number)
    elif source == "Binary" and target == "Hexadecimal":
        result, steps = binary_to_hexadecimal(number)
    elif source == "Octal" and target == "Binary":
        result, steps = octal_to_binary(number)
    elif source == "Octal" and target == "Hexadecimal":
        result, steps = octal_to_hexadecimal(number)
    elif source == "Hexadecimal" and target == "Binary":
        result, steps = hexadecimal_to_binary(number)
    elif source == "Hexadecimal" and target == "Octal":
        result, steps = hexadecimal_to_octal(number)
    else:
        result = "Conversion not implemented!"
        steps = [result]

    result_label_conv.config(text=f"Result: {result}")
    steps_text_conv.delete(1.0, tk.END)
    steps_text_conv.insert(tk.END, "\n".join(steps))

def convert_result(result, target_base):
    steps = []

    # The value can be a float or a string
    try:
        # Keep it as a string if it is not a float
        num = float(result)
    except ValueError:
        num = result

    # Convert to the target base
    if target_base == "Decimal":
        return str(num), steps
    elif target_base == "Binary":
        return decimal_to_binary(num)
    elif target_base == "Octal":
        return decimal_to_octal(num)
    elif target_base == "Hexadecimal":
        return decimal_to_hexadecimal(num)
    else:
        return "Invalid output base!", []

def to_decimal(num, base):
    steps = []

    # A fraction, e.g. 1011/01
    if "/" in num:
        numerator, denominator = num.split('/')
        steps.append(f"Number read as a fraction: {num}")
        steps.append(f"Numerator: {numerator}, denominator: {denominator}")

        # Convert both to decimal
        try:
            if base == "Binary":
                numerator_decimal, numerator_steps = binary_to_decimal(numerator)
                denominator_decimal, denominator_steps = binary_to_decimal(denominator)
            elif base == "Octal":
                numerator_decimal, numerator_steps = octal_to_decimal(numerator)
                denominator_decimal, denominator_steps = octal_to_decimal(denominator)
            elif base == "Hexadecimal":
                numerator_decimal, numerator_steps = hexadecimal_to_decimal(numerator)
                denominator_decimal, denominator_steps = hexadecimal_to_decimal(denominator)
            else:
                raise ValueError("Invalid base!")

            steps += numerator_steps + denominator_steps
        except ValueError as e:
            return f"Error: {e}", ["Error: the fraction could not be converted."]

        # Division by zero
        if float(denominator_decimal) == 0:
            return "Error: division by zero!", ["Error: the denominator cannot be zero."]

        # Divide
        result = float(numerator_decimal) / float(denominator_decimal)
        steps.append(f"Dividing: {numerator_decimal} ÷ {denominator_decimal} = {result}")
        return str(result), steps

    # Not a fraction
    else:
        # Check the digits
        if base == "Binary":
            if any(bit not in '01' for bit in num.replace('.', '').replace('-', '')):
                return "Error: invalid binary number!", ["Error: a binary number can only have the digits 0 and 1."]
        elif base == "Octal":
            if any(bit not in '01234567' for bit in num.replace('.', '').replace('-', '')):
                return "Error: invalid octal number!", ["Error: an octal number can only have the digits 0 to 7."]
        elif base == "Hexadecimal":
            if any(bit not in '0123456789ABCDEFabcdef' for bit in num.replace('.', '').replace('-', '')):
                return "Error: invalid hexadecimal number!", ["Error: a hexadecimal number can only have the digits 0-9 and A-F."]
        else:
            raise ValueError("Invalid base!")

    # Convert to decimal
    if base == "Binary":
        result, steps = binary_to_decimal(str(num))
        return result, steps
    elif base == "Octal":
        result, steps = octal_to_decimal(str(num))
        return result, steps
    elif base == "Hexadecimal":
        result, steps = hexadecimal_to_decimal(str(num))
        return result, steps
    else:
        raise ValueError("Invalid base!")

def calculate():
    num1 = num1_entry.get()
    num2 = num2_entry.get()
    operation = operation_var.get()
    base1 = base1_var.get()
    base2 = base2_var.get()
    result_base = result_base_var.get()

    num1 = num1.replace(',', '.')
    num2 = num2.replace(',', '.')

    try:
        # Both numbers to decimal
        if base1 == "Decimal":
            num1_decimal = parse_decimal(num1)
            steps1 = [f"Input in base 10: {num1} -> {num1_decimal}"]
        else:
            num1_decimal, steps1 = to_decimal(num1, base1)

        if base2 == "Decimal":
            num2_decimal = parse_decimal(num2)
            steps2 = [f"Input in base 10: {num2} -> {num2_decimal}"]
        else:
            num2_decimal, steps2 = to_decimal(num2, base2)

        num1_decimal = float(num1_decimal)
        num2_decimal = float(num2_decimal)

        # Calculate
        if operation == "+":
            result_decimal = num1_decimal + num2_decimal
            operation_steps = [f"Adding: {num1_decimal} + {num2_decimal} = {result_decimal}"]
        elif operation == "-":
            result_decimal = num1_decimal - num2_decimal
            operation_steps = [f"Subtracting: {num1_decimal} - {num2_decimal} = {result_decimal}"]
        elif operation == "*":
            result_decimal = num1_decimal * num2_decimal
            operation_steps = [f"Multiplying: {num1_decimal} * {num2_decimal} = {result_decimal}"]
        elif operation == "/":
            if num2_decimal == 0:
                raise ValueError("Cannot divide by zero!")
            result_decimal = num1_decimal / num2_decimal
            operation_steps = [f"Dividing: {num1_decimal} / {num2_decimal} = {result_decimal}"]
        else:
            raise ValueError("Invalid operation!")

        # Result in the chosen base
        result, conversion_steps = convert_result(str(result_decimal), result_base)
        steps = steps1 + steps2 + operation_steps + conversion_steps

        # Show the result and the steps
        result_label_calc.config(text=f"Result: {result}")
        steps_text_calc.delete(1.0, tk.END)
        steps_text_calc.insert(tk.END, "\n".join(steps))

    except ValueError as e:
        result_label_calc.config(text=f"Error: {e}")
        steps_text_calc.delete(1.0, tk.END)
        steps_text_calc.insert(tk.END, f"Error: {e}")

# User interface
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Number Base Converter and Calculator")
    root.geometry("700x700")

    # Main menu
    menu_frame = tk.Frame(root)
    menu_frame.pack(pady=50)

    menu_label = tk.Label(menu_frame, text="Choose an option:", font=("Arial", 16))
    menu_label.pack(pady=20)

    conversion_button = tk.Button(menu_frame, text="1. Base conversion", font=("Arial", 14), command=open_conversion)
    conversion_button.pack(pady=10)

    calculator_button = tk.Button(menu_frame, text="2. Calculator", font=("Arial", 14), command=open_calculator)
    calculator_button.pack(pady=10)

    quit_button = tk.Button(menu_frame, text="3. Quit", font=("Arial", 14), command=root.destroy)
    quit_button.pack(pady=10)

    # Conversion screen
    conversion_frame = tk.Frame(root)
    label = tk.Label(conversion_frame, text="Number:", font=("Arial", 14))
    label.pack(pady=10)
    entry = tk.Entry(conversion_frame, font=("Arial", 14))
    entry.pack(pady=5)

    from_option = tk.StringVar(conversion_frame)
    from_option.set("Decimal")
    to_option = tk.StringVar(conversion_frame)
    to_option.set("Binary")

    frame_options = tk.Frame(conversion_frame)
    frame_options.pack(pady=10)
    tk.Label(frame_options, text="From:", font=("Arial", 12)).grid(row=0, column=0, padx=10)
    tk.OptionMenu(frame_options, from_option, "Decimal", "Binary", "Octal", "Hexadecimal").grid(row=0, column=1)
    tk.Label(frame_options, text="To:", font=("Arial", 12)).grid(row=0, column=2, padx=10)
    tk.OptionMenu(frame_options, to_option, "Decimal", "Binary", "Octal", "Hexadecimal").grid(row=0, column=3)

    button = tk.Button(conversion_frame, text="Convert", command=convert, font=("Arial", 14), bg="lightblue")
    button.pack(pady=20)

    result_label_conv = tk.Label(conversion_frame, text="Result:", font=("Arial", 14), fg="green")
    result_label_conv.pack(pady=10)

    steps_text_conv = tk.Text(conversion_frame, width=80, height=20, font=("Arial", 10))
    steps_text_conv.pack(pady=10)

    back_button1 = tk.Button(conversion_frame, text="Back to menu", command=back_to_menu, font=("Arial", 12), bg="lightgrey")
    back_button1.pack(pady=10)

    # Calculator screen
    calculator_frame = tk.Frame(root)

    num1_label = tk.Label(calculator_frame, text="Number 1:", font=("Arial", 12))
    num1_label.pack()

    num1_entry = tk.Entry(calculator_frame)
    num1_entry.pack(pady=5)

    base1_var = tk.StringVar()
    base1_var.set("Decimal")

    base1_menu = tk.OptionMenu(calculator_frame, base1_var, "Decimal", "Binary", "Octal", "Hexadecimal")
    base1_menu.pack(pady=5)

    operation_label = tk.Label(calculator_frame, text="Operation:", font=("Arial", 12))
    operation_label.pack()

    operation_var = tk.StringVar()
    operation_var.set("+")

    operation_menu = tk.OptionMenu(calculator_frame, operation_var, "+", "-", "*", "/")
    operation_menu.pack(pady=5)

    num2_label = tk.Label(calculator_frame, text="Number 2:", font=("Arial", 12))
    num2_label.pack()

    num2_entry = tk.Entry(calculator_frame)
    num2_entry.pack(pady=5)

    base2_var = tk.StringVar()
    base2_var.set("Decimal")

    base2_menu = tk.OptionMenu(calculator_frame, base2_var, "Decimal", "Binary", "Octal", "Hexadecimal")
    base2_menu.pack(pady=5)

    result_base_var = tk.StringVar()
    result_base_var.set("Decimal")

    result_base_label = tk.Label(calculator_frame, text="Base of the result:", font=("Arial", 10))
    result_base_label.pack(pady=5)

    result_base_menu = tk.OptionMenu(calculator_frame, result_base_var, "Decimal", "Binary", "Octal", "Hexadecimal")
    result_base_menu.pack(pady=5)

    calculate_button = tk.Button(calculator_frame, text="Calculate", command=calculate, font=("Arial", 14), bg="lightblue")
    calculate_button.pack(pady=10)

    result_label_calc = tk.Label(calculator_frame, text="Result: ", font=("Arial", 12), fg="green")
    result_label_calc.pack(pady=5)

    steps_text_calc = tk.Text(calculator_frame, height=10, width=60)
    steps_text_calc.pack()

    back_button2 = tk.Button(calculator_frame, text="Back to menu", command=back_to_menu, font=("Arial", 12), bg="lightgrey")
    back_button2.pack(pady=10)

    root.mainloop()