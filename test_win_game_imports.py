# coding:utf-8
"""Test win_game.py imports and logic"""
import sys
sys.path.insert(0, 'C:\\D\\18_trae\\gsb_0309')

print("=" * 60)
print("Testing win_game.py import patterns and type checking")
print("=" * 60)

# Simulate exact import pattern from win_game.py
from MyChess.Chess_Core import Chessboard
from MyChess.Chess_Core import Point
from MyChess.Chess_Core import Chessman

print("\n1. Testing basic imports:")
print(f"  Chessboard: {Chessboard}")
print(f"  Point module: {Point}")
print(f"  Chessman: {Chessman}")

print("\n2. Testing Chessman class access (exact pattern used in win_game.py):")
classes_to_check = ['Rook', 'Knight', 'Cannon', 'Mandarin', 'Elephant', 'Pawn', 'King']
for cls_name in classes_to_check:
    cls = getattr(Chessman, cls_name, None)
    print(f"  Chessman.{cls_name}: {cls}")
    if cls is None:
        print(f"  FAIL: Chessman.{cls_name} is missing!")
        sys.exit(1)

print("\n3. Testing isinstance checks (exact pattern used in win_game.py creat_sprite_group):")
cbd = Chessboard.Chessboard('test')
cbd.init_board()

# Test a few pieces
test_pieces = [
    ('red_rook_left', Chessman.Rook, 'Rook'),
    ('red_knight_left', Chessman.Knight, 'Knight'),
    ('red_cannon_left', Chessman.Cannon, 'Cannon'),
    ('red_king', Chessman.King, 'King'),
    ('red_elephant_left', Chessman.Elephant, 'Elephant'),
    ('red_mandarin_left', Chessman.Mandarin, 'Mandarin'),
    ('red_pawn_1', Chessman.Pawn, 'Pawn'),
    ('black_rook_left', Chessman.Rook, 'Rook'),
    ('black_king', Chessman.King, 'King'),
]

all_pass = True
for name, expected_class, type_name in test_pieces:
    piece = cbd.get_chessman_by_name(name)
    result = isinstance(piece, expected_class)
    status = "PASS" if result else "FAIL"
    if not result:
        all_pass = False
    print(f"  {status}: isinstance({name}, Chessman.{type_name}) = {result}")

print("\n4. Testing inheritance:")
for name, expected_class, type_name in test_pieces:
    piece = cbd.get_chessman_by_name(name)
    result = isinstance(piece, Chessman.Chessman)
    status = "PASS" if result else "FAIL"
    if not result:
        all_pass = False
    print(f"  {status}: isinstance({name}, Chessman.Chessman) = {result}")

print("\n5. Testing Point usage (as in win_game.py):")
p = Point.Point(4, 5)
print(f"  Point.Point(4, 5): x={p.x}, y={p.y}")

print("\n" + "=" * 60)
if all_pass:
    print("ALL TESTS PASSED! ✓")
    print("\nThe win_game.py should work correctly with the refactored code!")
else:
    print("SOME TESTS FAILED! ✗")
print("=" * 60)
