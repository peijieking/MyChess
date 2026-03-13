# coding:utf-8
import sys
sys.path.insert(0, 'C:\\D\\18_trae\\gsb_0309')

from MyChess.Chess_Core import Chessman, Chessboard, Point

print("=" * 60)
print("Testing refactored Chessman module")
print("=" * 60)

all_passed = True

# Test 1: Check all classes are accessible
print("\n1. Checking class accessibility:")
classes_to_check = [
    ('Chessman.Rook', Chessman.Rook),
    ('Chessman.Knight', Chessman.Knight), 
    ('Chessman.Cannon', Chessman.Cannon),
    ('Chessman.Mandarin', Chessman.Mandarin),
    ('Chessman.Elephant', Chessman.Elephant),
    ('Chessman.Pawn', Chessman.Pawn),
    ('Chessman.King', Chessman.King),
    ('Chessman.Chessman', Chessman.Chessman),
]
for name, cls in classes_to_check:
    print(f"  {name}: {cls}")

# Test 2: Check helper functions
print("\n2. Checking helper functions:")
result = Chessman.num_between(5, 1, 3)
print(f"  Chessman.num_between(5, 1, 3): {result}")
if not result:
    all_passed = False

# Test 3: Test Chessboard initialization
print("\n3. Testing Chessboard initialization:")
cbd = Chessboard.Chessboard('test')
cbd.init_board()
total = len(cbd.chessmans_hash)
print(f"  Total chessmans: {total} (expected: 32)")
if total != 32:
    all_passed = False

# Test 4: Test isinstance checks (critical for win_game.py)
print("\n4. Testing isinstance checks (as used in win_game.py):")
test_cases = [
    ('red_rook_left', 'Rook'),
    ('red_knight_left', 'Knight'),
    ('red_cannon_left', 'Cannon'),
    ('red_king', 'King'),
    ('red_elephant_left', 'Elephant'),
    ('red_mandarin_left', 'Mandarin'),
    ('red_pawn_1', 'Pawn'),
    ('black_rook_left', 'Rook'),
    ('black_king', 'King'),
]

for name, expected_type in test_cases:
    chessman = cbd.get_chessman_by_name(name)
    expected_class = getattr(Chessman, expected_type)
    result = isinstance(chessman, expected_class)
    status = "PASS" if result else "FAIL"
    if not result:
        all_passed = False
    print(f"  {status}: isinstance({name}, Chessman.{expected_type}) = {result}")

# Test 5: Test creat_sprite_group logic (exact pattern from win_game.py)
print("\n5. Testing creat_sprite_group logic (as in win_game.py):")
piece_counts = {'Rook': 0, 'Knight': 0, 'Cannon': 0, 'Mandarin': 0, 'Elephant': 0, 'Pawn': 0, 'King': 0}

for chessman in cbd.chessmans_hash.values():
    if chessman.is_red:
        if isinstance(chessman, Chessman.Rook):
            piece_counts['Rook'] += 1
        elif isinstance(chessman, Chessman.Cannon):
            piece_counts['Cannon'] += 1
        elif isinstance(chessman, Chessman.Knight):
            piece_counts['Knight'] += 1
        elif isinstance(chessman, Chessman.King):
            piece_counts['King'] += 1
        elif isinstance(chessman, Chessman.Elephant):
            piece_counts['Elephant'] += 1
        elif isinstance(chessman, Chessman.Mandarin):
            piece_counts['Mandarin'] += 1
        else:
            piece_counts['Pawn'] += 1
    else:
        if isinstance(chessman, Chessman.Rook):
            piece_counts['Rook'] += 1
        elif isinstance(chessman, Chessman.Cannon):
            piece_counts['Cannon'] += 1
        elif isinstance(chessman, Chessman.Knight):
            piece_counts['Knight'] += 1
        elif isinstance(chessman, Chessman.King):
            piece_counts['King'] += 1
        elif isinstance(chessman, Chessman.Elephant):
            piece_counts['Elephant'] += 1
        elif isinstance(chessman, Chessman.Mandarin):
            piece_counts['Mandarin'] += 1
        else:
            piece_counts['Pawn'] += 1

print(f"  Piece counts: {piece_counts}")
expected = {'Rook': 4, 'Knight': 4, 'Cannon': 4, 'Mandarin': 4, 'Elephant': 4, 'Pawn': 10, 'King': 2}
for piece, count in piece_counts.items():
    if count != expected[piece]:
        print(f"  FAIL: {piece} count is {count}, expected {expected[piece]}")
        all_passed = False
print(f"  Expected:      {expected}")

# Test 6: Test movement calculation
print("\n6. Testing movement calculation:")
cbd.calc_chessmans_moving_list()
for name, chessman in list(cbd.chessmans_hash.items())[:5]:
    print(f"  {name} has {len(chessman.moving_list)} possible moves")

# Test 7: Test direct import patterns
print("\n7. Testing alternative import patterns:")
try:
    from MyChess.Chess_Core.Chessman import Rook, Knight
    print(f"  from Chessman import Rook: {Rook}")
    print(f"  from Chessman import Knight: {Knight}")
except Exception as e:
    print(f"  FAIL: {e}")
    all_passed = False

try:
    from MyChess.Chess_Core.Chessman import *
    print(f"  from Chessman import * works")
    print(f"    Rook: {Rook}")
    print(f"    King: {King}")
except Exception as e:
    print(f"  FAIL: {e}")
    all_passed = False

# Test 8: Test Point module
print("\n8. Testing Point module:")
p = Point.Point(4, 5)
print(f"  Point(4, 5): x={p.x}, y={p.y}")

print("\n" + "=" * 60)
if all_passed:
    print("ALL TESTS PASSED! ✓")
else:
    print("SOME TESTS FAILED! ✗")
print("=" * 60)

