import sys
import os

# 确保项目根目录在Python路径中
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from Chess_Core import Chessman

# 检查Rook类是否可用
try:
    print(f"Chessman.Rook: {Chessman.Rook}")
    print("Rook类可用!")
except AttributeError as e:
    print(f"Rook类不可用: {e}")

# 检查其他棋子类
print(f"Chessman.Knight: {getattr(Chessman, 'Knight', '不可用')}")
print(f"Chessman.Cannon: {getattr(Chessman, 'Cannon', '不可用')}")
print(f"Chessman.King: {getattr(Chessman, 'King', '不可用')}")
print(f"Chessman.Mandarin: {getattr(Chessman, 'Mandarin', '不可用')}")
print(f"Chessman.Elephant: {getattr(Chessman, 'Elephant', '不可用')}")
print(f"Chessman.Pawn: {getattr(Chessman, 'Pawn', '不可用')}")