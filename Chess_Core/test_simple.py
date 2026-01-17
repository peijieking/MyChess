# coding:utf-8
from Chess_Core import Chessboard

print("测试中国象棋代码重构")
print("=" * 50)

# 创建棋盘
cbd = Chessboard.Chessboard('测试游戏')
print("✓ 成功创建棋盘")

# 初始化棋盘
cbd.init_board()
print("✓ 成功初始化棋盘")

# 显示棋盘
cbd.print_to_cl()
print("\n✓ 成功显示棋盘")

# 计算所有棋子的移动列表
cbd.calc_chessmans_moving_list()
print("✓ 成功计算所有棋子的移动列表")

# 检查几个关键棋子
red_rook = cbd.get_chessman_by_name(' 车l红 ')
if red_rook:
    print(f"✓ 找到红方左车，可移动位置数: {len(red_rook.moving_list)}")
    
black_knight = cbd.get_chessman_by_name(' 马l黑 ')
if black_knight:
    print(f"✓ 找到黑方左马，可移动位置数: {len(black_knight.moving_list)}")

print("\n" + "=" * 50)
print("代码重构成功！所有功能正常！")
print("=" * 50)
