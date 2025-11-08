import numpy as np
import json

class HandwritingGenerator:
    """
    Generates realistic handwriting strokes for text.
    Uses actual letter shapes and natural variations.
    """
    
    def __init__(self):
        # Define actual stroke patterns for each character
        # Format: list of (x, y) coordinates relative to character start
        self.letter_strokes = {
            # Lowercase letters
            'a': [[(0, 10), (5, 0), (10, 10), (10, 20), (0, 20), (5, 15), (10, 20)]],
            'b': [[(0, 0), (0, 20)], [(0, 10), (8, 8), (8, 20), (0, 20)]],
            'c': [[(10, 8), (2, 8), (0, 12), (2, 20), (10, 20)]],
            'd': [[(10, 0), (10, 20)], [(10, 10), (2, 8), (0, 14), (2, 20), (10, 20)]],
            'e': [[(10, 12), (0, 12), (0, 8), (10, 8), (10, 20), (0, 20)]],
            'h': [[(0, 0), (0, 20)], [(0, 10), (8, 10), (8, 20)]],
            'i': [[(2, 8), (2, 20)], [(2, 4), (2, 5)]],  # dot is separate
            'l': [[(2, 0), (2, 20)]],
            'n': [[(0, 10), (0, 20)], [(0, 10), (8, 10), (8, 20)]],
            'o': [[(5, 8), (2, 10), (2, 18), (5, 20), (8, 18), (8, 10), (5, 8)]],
            'p': [[(0, 10), (0, 25)], [(0, 10), (8, 10), (8, 20), (0, 20)]],
            'r': [[(0, 10), (0, 20)], [(0, 10), (6, 10), (8, 12)]],
            's': [[(8, 10), (2, 10), (2, 14), (8, 14), (8, 20), (2, 20)]],
            't': [[(4, 5), (4, 18), (8, 20)], [(0, 10), (8, 10)]],
            'u': [[(0, 10), (0, 18), (8, 20), (8, 10), (8, 20)]],
            'w': [[(0, 10), (2, 20), (5, 15), (8, 20), (10, 10)]],
            'x': [[(0, 10), (8, 20)], [(8, 10), (0, 20)]],
            'y': [[(0, 10), (4, 18), (8, 10)], [(4, 18), (4, 25), (2, 27)]],
            
            # Uppercase letters
            'A': [[(0, 20), (6, 0), (12, 20)], [(3, 12), (9, 12)]],
            'B': [[(0, 0), (0, 20)], [(0, 0), (8, 0), (10, 5), (8, 10), (0, 10)], [(0, 10), (8, 10), (10, 15), (8, 20), (0, 20)]],
            'C': [[(12, 4), (4, 0), (0, 8), (0, 16), (4, 20), (12, 16)]],
            'D': [[(0, 0), (0, 20)], [(0, 0), (8, 0), (12, 6), (12, 14), (8, 20), (0, 20)]],
            'E': [[(10, 0), (0, 0), (0, 20), (10, 20)], [(0, 10), (8, 10)]],
            'H': [[(0, 0), (0, 20)], [(10, 0), (10, 20)], [(0, 10), (10, 10)]],
            'I': [[(0, 0), (8, 0)], [(4, 0), (4, 20)], [(0, 20), (8, 20)]],
            'L': [[(0, 0), (0, 20), (10, 20)]],
            'O': [[(6, 0), (2, 2), (0, 8), (0, 16), (2, 20), (10, 20), (12, 16), (12, 8), (10, 2), (6, 0)]],
            'P': [[(0, 0), (0, 20)], [(0, 0), (8, 0), (10, 4), (8, 10), (0, 10)]],
            'S': [[(10, 2), (6, 0), (2, 2), (2, 8), (6, 10), (8, 12), (8, 18), (4, 20), (0, 18)]],
            'T': [[(0, 0), (10, 0)], [(5, 0), (5, 20)]],
            'W': [[(0, 0), (2, 20), (6, 10), (10, 20), (12, 0)]],
            
            # Numbers
            '0': [[(5, 0), (2, 2), (0, 8), (0, 16), (2, 20), (8, 20), (10, 16), (10, 8), (8, 2), (5, 0)]],
            '1': [[(4, 4), (6, 0), (6, 20)]],
            '2': [[(0, 4), (4, 0), (10, 0), (10, 8), (0, 20), (10, 20)]],
            '3': [[(0, 2), (8, 0), (10, 6), (8, 10), (6, 10)], [(6, 10), (8, 10), (10, 14), (8, 20), (0, 18)]],
            '4': [[(8, 0), (8, 20)], [(8, 0), (0, 14), (10, 14)]],
            '5': [[(10, 0), (2, 0), (2, 10), (8, 10), (10, 14), (8, 20), (2, 20)]],
            '6': [[(8, 2), (4, 0), (2, 4), (2, 18), (4, 20), (8, 18), (10, 14), (8, 10), (2, 10)]],
            '7': [[(0, 0), (10, 0), (4, 20)]],
            '8': [[(5, 0), (2, 2), (2, 8), (5, 10), (8, 8), (8, 2), (5, 0)], [(5, 10), (2, 12), (2, 18), (5, 20), (8, 18), (8, 12), (5, 10)]],
            '9': [[(8, 18), (6, 20), (2, 18), (0, 14), (2, 10), (8, 10), (10, 14), (10, 2), (6, 0)]],
            
            # Symbols
            '+': [[(5, 2), (5, 12)], [(0, 7), (10, 7)]],
            '-': [[(0, 10), (8, 10)]],
            '=': [[(0, 8), (10, 8)], [(0, 14), (10, 14)]],
            '×': [[(0, 0), (10, 10)], [(10, 0), (0, 10)]],
            '(': [[(6, 0), (2, 6), (2, 14), (6, 20)]],
            ')': [[(2, 0), (6, 6), (6, 14), (2, 20)]],
            '.': [[(2, 18), (2, 20), (4, 20), (4, 18), (2, 18)]],
            ',': [[(2, 18), (2, 20), (1, 22)]],
            ':': [[(2, 8), (2, 10)], [(2, 16), (2, 18)]],
            '/': [[(0, 20), (8, 0)]],
        }
        
        # Character widths
        self.char_widths = {
            'a': 12, 'b': 12, 'c': 12, 'd': 12, 'e': 12,
            'h': 12, 'i': 6, 'l': 6, 'n': 12, 'o': 12,
            'p': 12, 'r': 10, 's': 12, 't': 10, 'u': 12,
            'w': 14, 'x': 12, 'y': 12,
            'A': 14, 'B': 14, 'C': 14, 'D': 14, 'E': 12,
            'H': 14, 'I': 10, 'L': 12, 'O': 14, 'P': 12,
            'S': 12, 'T': 12, 'W': 16,
            '0': 12, '1': 8, '2': 12, '3': 12, '4': 12,
            '5': 12, '6': 12, '7': 12, '8': 12, '9': 12,
            ' ': 8, '+': 12, '-': 10, '=': 12, '×': 12,
            '(': 8, ')': 8, '.': 6, ',': 6, ':': 6, '/': 10
        }
    
    def text_to_strokes(self, text):
        """
        Convert text to stroke data with timing.
        Returns: List of stroke points for canvas drawing.
        """
        strokes = []
        x_pos = 50  # Starting x position
        y_baseline = 150  # Baseline y position
        time = 0
        
        for char in text:
            if char == ' ':
                x_pos += 20
                time += 100  # Pause for space
                continue
            
            if char == '\n':
                x_pos = 50
                y_baseline += 50
                time += 200
                continue
            
            # Get strokes for this character
            char_strokes = self.letter_strokes.get(char.lower() if char.lower() in self.letter_strokes else char, None)
            
            if char_strokes:
                for stroke_path in char_strokes:
                    # Start of stroke
                    first_point = stroke_path[0]
                    strokes.append({
                        'x': x_pos + first_point[0],
                        'y': y_baseline + first_point[1],
                        'type': 'start',
                        'time': time
                    })
                    time += 20
                    
                    # Draw the stroke
                    for point in stroke_path[1:]:
                        strokes.append({
                            'x': x_pos + point[0],
                            'y': y_baseline + point[1],
                            'type': 'move',
                            'time': time
                        })
                        time += 20
                    
                    # End stroke
                    last_point = stroke_path[-1]
                    strokes.append({
                        'x': x_pos + last_point[0],
                        'y': y_baseline + last_point[1],
                        'type': 'end',
                        'time': time
                    })
                    time += 30
            
            # Move to next character
            width = self.char_widths.get(char, 12)
            x_pos += width + 4
            
            # Add small pause between characters
            time += 40
        
        return strokes


# Test it
if __name__ == "__main__":
    generator = HandwritingGenerator()
    strokes = generator.text_to_strokes("Hello World 123")
    print(json.dumps(strokes[:30], indent=2))
    print(f"\nTotal strokes: {len(strokes)}")
    print(f"Duration: {strokes[-1]['time']}ms")