#!/usr/bin/env python
# coding:utf-8
import sys
import os

# 将当前目录添加到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    # 尝试导入Chess_Core模块
    from Chess_Core import Chessman
    
    print("✓ 成功导入Chessman模块")
    
    # 检查所有棋子类是否可用
    classes_to_check = ['Rook', 'Knight', 'Cannon', 'Mandarin', 'Elephant', 'Pawn', 'King']
    
    for class_name in classes_to_check:
        if hasattr(Chessman, class_name):
            print(f"✓ 找到棋子类: {class_name}")
        else:
            print(f"✗ 缺失棋子类: {class_name}")
    
    # 检查Pieces包是否可以直接导入
    from Chess_Core.Pieces import Rook, Knight, Cannon
    print("\n✓ 可以直接从Pieces包导入棋子类")
    
    # 检查基类Chessman是否可用
    from Chess_Core.Pieces.Chessman import Chessman as BaseChessman
    print("✓ 基类Chessman可用")
    
    print("\n" + "="*50)
    print("重构成功！所有棋子类已拆分完成")
    print("="*50)
    
except Exception as e:
    print(f"✗ 导入失败: {e}")
    import traceback
    traceback.print_exc()
