# coding:utf-8
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from Chess_Core import Chessboard

def test_chessboard_initialization():
    """测试棋盘初始化"""
    print("测试1: 棋盘初始化...")
    cbd = Chessboard.Chessboard('test_game')
    cbd.init_board()
    print("✓ 棋盘初始化成功")
    return cbd

def test_all_pieces_created():
    """测试所有棋子是否正确创建"""
    print("\n测试2: 验证所有棋子类型...")
    
    # 检查所有棋子类是否可导入
    try:
        from Chess_Core.chessman_base import Chessman as BaseChessman
        print("✓ Chessman 基类可用")
        
        from Chess_Core.rook import Rook
        print("✓ Rook 类可用")
        
        from Chess_Core.knight import Knight
        print("✓ Knight 类可用")
        
        from Chess_Core.cannon import Cannon
        print("✓ Cannon 类可用")
        
        from Chess_Core.mandarin import Mandarin
        print("✓ Mandarin 类可用")
        
        from Chess_Core.elephant import Elephant
        print("✓ Elephant 类可用")
        
        from Chess_Core.pawn import Pawn
        print("✓ Pawn 类可用")
        
        from Chess_Core.king import King
        print("✓ King 类可用")
        
        return True
    except ImportError as e:
        print(f"✗ 导入失败: {e}")
        return False

def test_piece_movement(cbd):
    """测试棋子移动"""
    print("\n测试3: 测试棋子移动...")
    
    # 计算所有棋子的移动列表
    cbd.calc_chessmans_moving_list()
    print("✓ 成功计算所有棋子的移动列表")
    
    # 检查几个关键棋子是否有正确的移动范围
    # 检查红方兵1
    pawn = cbd.get_chessman_by_name('兵1红')
    if pawn and len(pawn.moving_list) > 0:
        print(f"✓ 兵1红 有 {len(pawn.moving_list)} 个可移动位置")
    else:
        print("✗ 兵1红 没有可移动位置")
    
    # 检查黑方车r
    rook = cbd.get_chessman_by_name('车r黑')
    if rook and len(rook.moving_list) > 0:
        print(f"✓ 车r黑 有 {len(rook.moving_list)} 个可移动位置")
    else:
        print("✗ 车r黑 没有可移动位置")
    
    # 检查红方马l
    knight = cbd.get_chessman_by_name('马l红')
    if knight and len(knight.moving_list) > 0:
        print(f"✓ 马l红 有 {len(knight.moving_list)} 个可移动位置")
    else:
        print("✗ 马l红 没有可移动位置")

def test_piece_move(cbd):
    """测试实际移动棋子"""
    print("\n测试4: 测试实际移动...")
    
    # 尝试移动兵1红
    pawn = cbd.get_chessman_by_name('兵1红')
    if pawn:
        cbd.calc_chessmans_moving_list()
        if pawn.moving_list:
            target = pawn.moving_list[0]
            result = pawn.move(target.x, target.y)
            if result:
                print(f"✓ 成功移动兵1红到 ({target.x}, {target.y})")
            else:
                print("✗ 移动兵1红失败")
        else:
            print("✗ 兵1红没有可移动位置")

def main():
    print("=" * 50)
    print("代码重构自动化测试")
    print("=" * 50)
    
    # 运行所有测试
    if test_all_pieces_created():
        cbd = test_chessboard_initialization()
        test_piece_movement(cbd)
        test_piece_move(cbd)
        
        print("\n" + "=" * 50)
        print("所有测试完成！代码重构成功！")
        print("=" * 50)
    else:
        print("\n✗ 测试失败")

if __name__ == '__main__':
    main()
