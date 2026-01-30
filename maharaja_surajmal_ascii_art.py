#!/usr/bin/env python3
"""
ASCII Art Generator: Maharaja Surajmal

This program generates an ASCII-style image of Maharaja Surajmal,
the legendary Jat ruler of Bharatpur (1707-1763), known as the
"Plato of the Jat People" for his wisdom and military prowess.

Portrait Features:
- Royal turban (pagdi) with ornament
- Tilak, mustache, jewelry
- Traditional royal attire
"""

# Global constants
WIDTH = 50
CENTER = WIDTH // 2


def print_header():
    """Print the title header."""
    border = ""
    for i in range(WIDTH):
        border += "="
    
    print(border)
    print("          MAHARAJA SURAJMAL OF BHARATPUR")
    print("           The Plato of the Jat People")
    print("                  (1707 - 1763)")
    print(border)
    print()


def generate_turban_ornament():
    """Generate the kalgi (turban ornament)."""
    ornament = []
    
    for row in range(4):
        line = ""
        
        # ornament width changes per row
        if row == 0:
            ornament_width = 1
        elif row == 1:
            ornament_width = 3
        elif row == 2:
            ornament_width = 5
        else:
            ornament_width = 3
        
        start = CENTER - ornament_width // 2
        end = CENTER + ornament_width // 2 + 1
        
        for col in range(WIDTH):
            if col >= start and col < end:
                if col == start or col == end - 1:
                    line += "*"
                else:
                    line += "#"
            else:
                line += " "
        
        ornament.append(line)
    
    return ornament


def generate_turban():
    """Generate the royal turban (pagdi)."""
    turban = []
    
    for row in range(8):
        line = ""
        
        # turban width expands with each row
        if row < 6:
            row_width = 14 + row * 4
            if row_width > 38:
                row_width = 38  # Maximum width cap
            fill_char = '='
        else:
            # Bottom band rows
            if row == 6:
                row_width = 38
                fill_char = '='
            else:
                row_width = 36
                fill_char = '#'
        
        start = CENTER - row_width // 2
        end = CENTER + row_width // 2
        
        for col in range(WIDTH):
            if col == start or col == end - 1:
                line += "#"
            elif col > start and col < end - 1:
                line += fill_char
            else:
                line += " "
        
        turban.append(line)
    
    return turban


def generate_face():
    """Generate the face with features."""
    face = []
    face_width = 28
    
    features = [
        'forehead', 'tilak', 'eyebrows', 'eyes', 'cheeks',
        'nose_top', 'nose_bottom', 'mustache_top',
        'mustache_main', 'mouth', 'chin',
    ]
    
    for feature in features:
        line = ""
        start = CENTER - face_width // 2
        end = CENTER + face_width // 2
        
        # Inner loop: build each row column by column
        for col in range(WIDTH):
            char = " "
            
            # forehead
            if feature == 'forehead':
                if col == start or col == end - 1:
                    char = "|"
                elif col > start and col < end - 1:
                    char = " "
            
            # tilak mark
            elif feature == 'tilak':
                if col == start or col == end - 1:
                    char = "|"
                elif col == CENTER:
                    char = "*"
                elif col > start and col < end - 1:
                    char = " "
            
            # eyebrows
            elif feature == 'eyebrows':
                if col == start or col == end - 1:
                    char = "|"
                elif CENTER - 8 <= col <= CENTER - 4:
                    char = "~"
                elif CENTER + 4 <= col <= CENTER + 8:
                    char = "~"
                elif col > start and col < end - 1:
                    char = " "
            
            # eyes
            elif feature == 'eyes':
                if col == start or col == end - 1:
                    char = "|"
                elif col == CENTER - 6 or col == CENTER + 6:
                    char = "o"
                elif col > start and col < end - 1:
                    char = " "
            
            # cheeks
            elif feature == 'cheeks':
                if col == start or col == end - 1:
                    char = "|"
                elif col > start and col < end - 1:
                    char = " "
            
            # nose top
            elif feature == 'nose_top':
                if col == start or col == end - 1:
                    char = "|"
                elif col == CENTER:
                    char = "|"
                elif col > start and col < end - 1:
                    char = " "
            
            # nose bottom
            elif feature == 'nose_bottom':
                if col == start or col == end - 1:
                    char = "|"
                elif CENTER - 1 <= col <= CENTER + 1:
                    char = "V"
                elif col > start and col < end - 1:
                    char = " "
            
            # mustache top
            elif feature == 'mustache_top':
                if col == start or col == end - 1:
                    char = "|"
                elif CENTER - 10 <= col <= CENTER - 2:
                    char = "*"
                elif CENTER + 2 <= col <= CENTER + 10:
                    char = "*"
                elif col > start and col < end - 1:
                    char = " "
            
            # mustache with curls
            elif feature == 'mustache_main':
                if col == start or col == end - 1:
                    char = "|"
                elif col == CENTER - 12:
                    char = "("
                elif col == CENTER + 12:
                    char = ")"
                elif CENTER - 11 <= col <= CENTER - 2:
                    char = "*"
                elif CENTER + 2 <= col <= CENTER + 11:
                    char = "*"
                elif col > start and col < end - 1:
                    char = " "
            
            # mouth
            elif feature == 'mouth':
                if col == start or col == end - 1:
                    char = "|"
                elif CENTER - 3 <= col <= CENTER + 3:
                    char = "-"
                elif col > start and col < end - 1:
                    char = " "
            
            # chin
            elif feature == 'chin':
                if col == start:
                    char = "\\"
                elif col == end - 1:
                    char = "/"
                elif CENTER - 8 <= col <= CENTER + 8:
                    char = "_"
                elif col > start and col < end - 1:
                    char = " "
            
            line += char
        
        face.append(line)
    
    return face


def generate_necklace():
    """Generate the royal necklace using while loop."""
    necklace = []
    
    row = 0
    max_rows = 3
    
    while row < max_rows:
        line = ""
        necklace_width = 20 + row * 6
        
        start = CENTER - necklace_width // 2
        end = CENTER + necklace_width // 2
        
        col = 0
        while col < WIDTH:
            if col == start or col == end - 1:
                line += "#"
            elif col > start and col < end - 1:
                if (col - start) % 3 == 1:
                    line += "O"
                else:
                    line += "#"
            else:
                line += " "
            col += 1
        
        necklace.append(line)
        row += 1
    
    return necklace


def generate_attire():
    """Generate the royal attire."""
    attire = []
    
    for row in range(5):
        line = ""
        attire_width = 34 + (row * 3)
        
        start = CENTER - attire_width // 2
        end = CENTER + attire_width // 2
        
        for col in range(WIDTH):
            if col == start or col == end - 1:
                line += "@"
            elif col > start and col < end - 1:
                if (col + row) % 4 == 0:
                    line += "*"
                else:
                    line += "@"
            else:
                line += " "
        
        attire.append(line)
    
    return attire


def print_ascii_art(sections):
    """Print all sections of the ASCII art."""
    for section in sections:
        for line in section:
            print(line)


def print_historical_info():
    """Print historical information."""
    print("\n" + "=" * WIDTH)
    print("        ABOUT MAHARAJA SURAJMAL")
    print("=" * WIDTH)
    
    facts = [
        "Ruler of Bharatpur State (1755-1763)",
        "Known as 'Plato of the Jat People'",
        "Built the invincible Lohagarh Fort",
        "Never defeated in any battle",
    ]
    
    for idx, fact in enumerate(facts, 1):
        print(f"  {idx}. {fact}")
    
    print("=" * WIDTH)


def main():
    """Main function."""
    print_header()
    
    ornament = generate_turban_ornament()
    turban = generate_turban()
    face = generate_face()
    necklace = generate_necklace()
    attire = generate_attire()
    
    all_sections = [ornament, turban, face, necklace, attire]
    
    print_ascii_art(all_sections)
    print_historical_info()


# Program entry point
if __name__ == "__main__":
    main()
