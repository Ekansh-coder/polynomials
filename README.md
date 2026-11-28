# polynomials

## What It Is

A python program that takes any polynomial gives you the factored form along with it's rational zeroes!

It can handle missing powers, unordered terms, duplicate powers. It also avoids precision errors as it does not use floats.

## What It Uses

It uses python with only the math library, it can be run on the terminal.

## How It Works

1. First it converts the strings into an array with the exponent and it's coeffecient. 
2. First it finds the GCD, removes trailing zeroes and factors out x^k.
3. Then, it generates candidates for numerators and denominators then it uses synthetic dvision and rational root theorem to find the roots.
4. Once a root p/q is confirmed, it divides the polynomial by (qx-p).

## How To Run

### Locally (Requires python)

1. Clone the repository. 
2. Open the terminal in the same folder as the python file, then run this command.
```
python main.py
```

### With the .exe (No python required)

1. [Download and run the file!](https://github.com/Ekansh-coder/polynomials/releases/latest)