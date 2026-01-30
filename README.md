# ASCII Art Generator: Maharaja Surajmal

## Project Purpose

This project generates an ASCII-style image of **Maharaja Surajmal**, the legendary Jat ruler of Bharatpur (1707-1763), known as the "Plato of the Jat People".

The program uses **nested loops** and **conditional statements** to build an ASCII image through logic building.

---

## How the Code Works

The program creates different sections of the portrait using functions:

| Function | Description |
|----------|-------------|
| `generate_turban_ornament()` | Creates the kalgi (ornament) at top |
| `generate_turban()` | Builds the royal turban row by row |
| `generate_face()` | Draws facial features using conditionals |
| `generate_necklace()` | Creates jewelry using while loop |
| `generate_attire()` | Generates royal clothing pattern |

### Key Concepts Used

- **Nested loops**: Row and column iteration for 2D pattern
- **Conditional statements**: if/elif/else for feature placement
- **While loops**: Alternative iteration method
- **Functions**: Modular code organization
- **Lists**: Storing pattern data

### Code Structure

```
maharaja_surajmal_ascii_art.py
│
├── WIDTH, CENTER          # Global constants
├── print_header()         # Title display
├── generate_turban_ornament()
├── generate_turban()
├── generate_face()
├── generate_necklace()
├── generate_attire()
├── print_ascii_art()
├── print_historical_info()
└── main()                 # Entry point
```

---

## How to Run the Program

### Requirements
- Python 3.x

### Steps

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/maharaja-surajmal-ascii-art.git
```

2. Navigate to the folder:
```bash
cd maharaja-surajmal-ascii-art
```

3. Run the program:
```bash
python3 maharaja_surajmal_ascii_art.py
```

---

## Sample Output

```
==================================================
          MAHARAJA SURAJMAL OF BHARATPUR
           The Plato of the Jat People
                  (1707 - 1763)
==================================================

                         *                        
                        *#*                       
                       *###*                      
                        *#*                       
                  #============#                  
                ...
```

---

## Author

LPU Project-I Submission
