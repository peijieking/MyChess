import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Now try to import
from MyChess.Chess_Core.Pieces import Chessman, Rook, Cannon, Knight, King, Mandarin, Elephant, Pawn

print("Import successful!")
print(f"Chessman: {Chessman}")
print(f"Rook: {Rook}")
print(f"Cannon: {Cannon}")
print(f"Knight: {Knight}")
print(f"King: {King}")
print(f"Mandarin: {Mandarin}")
print(f"Elephant: {Elephant}")
print(f"Pawn: {Pawn}")