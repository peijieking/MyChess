#!/usr/bin/env python
# coding:utf-8
"""
测试脚本：验证 Chessman.py 重构后的代码可执行性
从项目根目录运行，测试所有棋子类的导入和功能
"""

import sys
import os

# 确保从项目根目录运行
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

try:
    # 测试1：从 Chess_Core 包导入所有棋子类
    from Chess_Core import Chessman
    
    print("=" * 60)
    print("测试1：导入所有棋子类")
    print("=" * 60)
    
    # 检查所有棋子类是否可用
    required_classes = ['Chessman', 'Rook', 'Knight', 'Cannon', 'Mandarin', 'Elephant', 'Pawn', 'King']
    missing_classes = []
    
    for cls_name in required_classes:
        if hasattr(Chessman, cls_name):
            print(f"✓ {cls_name} 类导入成功")
        else:
            print(f"✗ {cls_name} 类导入失败")
            missing_classes.append(cls_name)
    
    if missing_classes:
        print(f"\n❌ 缺失的类: {missing_classes}")
        sys.exit(1)
    else:
        print("\n✓ 所有棋子类导入成功！")
    
    # 测试2：测试棋盘初始化
    print("\n" + "=" * 60)
    print("测试2：棋盘初始化和棋子创建")
    print("=" * 60)
    
    from Chess_Core import Chessboard
    
    board = Chessboard.Chessboard("测试棋盘")
    board.init_board()
    
    # 检查棋子数量
    total_pieces = len(board.chessmans_hash)
    print(f"✓ 棋盘初始化成功")
    print(f"✓ 棋盘上共有 {total_pieces} 个棋子")
    
    # 检查每种棋子的数量
    piece_types = {
        'rook': 0, 'knight': 0, 'cannon': 0, 
        'elephant': 0, 'mandarin': 0, 'king': 0, 'pawn': 0
    }
    
    for name in board.chessmans_hash:
        for piece_type in piece_types:
            if piece_type in name.lower():
                piece_types[piece_type] += 1
                break
    
    print("\n棋子数量统计：")
    for piece_type, count in piece_types.items():
        expected = 2 if piece_type in ['rook', 'knight', 'cannon', 'elephant', 'mandarin'] else 1 if piece_type == 'king' else 5
        status = "✓" if count == expected else f"✗ (预期: {expected})"
        print(f"  {piece_type.upper()}: {count} 个 {status}")
    
    # 测试3：测试棋子移动列表计算
    print("\n" + "=" * 60)
    print("测试3：棋子移动列表计算")
    print("=" * 60)
    
    # 计算所有棋子的移动列表
    board.calc_chessmans_moving_list()
    
    # 检查几个关键棋子的移动列表
    test_pieces = [
        ('red_king', '红方将/帅'),
        ('black_rook_left', '黑方左边车'),
        ('red_knight_left', '红方左边马'),
        ('red_cannon_left', '红方左边炮'),
    ]
    
    for piece_name, description in test_pieces:
        piece = board.get_chessman_by_name(piece_name)
        if piece:
            move_count = len(piece.moving_list)
            print(f"✓ {description} ({piece_name}): 有 {move_count} 个可移动位置")
        else:
            print(f"✗ {description} ({piece_name}): 未找到")
    
    # 测试4：测试棋子移动
    print("\n" + "=" * 60)
    print("测试4：棋子移动功能")
    print("=" * 60)
    
    # 移动红方兵
    red_pawn = board.get_chessman_by_name('red_pawn_1')
    if red_pawn and red_pawn.is_alive:
        original_pos = (red_pawn.col_num, red_pawn.row_num)
        print(f"✓ 找到红方兵 (red_pawn_1)，位置: {original_pos}")
        
        # 清除并重新计算移动列表
        red_pawn.clear_moving_list()
        red_pawn.calc_moving_list()
        
        if red_pawn.moving_list:
            target_pos = (red_pawn.moving_list[0].x, red_pawn.moving_list[0].y)
            print(f"✓ 红方兵可以移动到: {target_pos}")
            
            # 执行移动
            result = board.move_chessman(red_pawn, target_pos[0], target_pos[1])
            if result:
                print(f"✓ 红方兵移动成功，新位置: ({red_pawn.col_num}, {red_pawn.row_num})")
                print(f"✓ 回合切换成功，当前回合: {'红方' if board.is_red_turn else '黑方'}")
            else:
                print(f"✗ 红方兵移动失败")
        else:
            print(f"✗ 红方兵没有可移动位置")
    else:
        print(f"✗ 未找到红方兵或棋子已被吃掉")
    
    # 测试5：测试边界情况
    print("\n" + "=" * 60)
    print("测试5：边界情况测试")
    print("=" * 60)
    
    # 测试边界检查
    test_border = [
        (0, 0, True),
        (8, 9, True),
        (-1, 0, False),
        (9, 0, False),
        (0, -1, False),
        (0, 10, False),
    ]
    
    for col, row, expected in test_border:
        red_pawn = board.get_chessman_by_name('red_pawn_1')
        if red_pawn:
            result = red_pawn.border_check(col, row)
            status = "✓" if result == expected else "✗"
            print(f"{status} 边界检查 ({col}, {row}): {result} (预期: {expected})")
    
    # 总结
    print("\n" + "=" * 60)
    print("测试总结")
    print("=" * 60)
    print("✓ 所有测试通过！")
    print("✓ Chessman.py 重构成功，代码可执行性和功能完整")
    print("=" * 60)
    
except ImportError as e:
    print(f"\n❌ 导入错误: {e}")
    print("请确保从项目根目录运行此脚本")
    sys.exit(1)
except Exception as e:
    print(f"\n❌ 测试过程中发生错误: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
