import sys
import os

# 确保项目根目录在Python路径中
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 尝试直接导入Pieces包
try:
    from Chess_Core.Pieces import Rook, Knight, Cannon, King, Mandarin, Elephant, Pawn
    print("直接从Pieces包导入成功!")
    print(f"Rook: {Rook}")
    print(f"Knight: {Knight}")
    print(f"Cannon: {Cannon}")
    print(f"King: {King}")
    print(f"Mandarin: {Mandarin}")
    print(f"Elephant: {Elephant}")
    print(f"Pawn: {Pawn}")
except Exception as e:
    print(f"直接导入失败: {e}")

# 尝试从Chessman模块导入
try:
    from Chess_Core import Chessman
    print("\n从Chessman模块导入成功!")
    print(f"Chessman.Rook: {getattr(Chessman, 'Rook', '不可用')}")
    print(f"Chessman.Knight: {getattr(Chessman, 'Knight', '不可用')}")
    print(f"Chessman.Cannon: {getattr(Chessman, 'Cannon', '不可用')}")
except Exception as e:
    print(f"从Chessman模块导入失败: {e}")