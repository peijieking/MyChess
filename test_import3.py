import sys
import os

# 确保项目根目录在Python路径中
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 尝试从Chessman模块导入
try:
    from Chess_Core import Chessman
    print("从Chessman模块导入成功!")
    
    # 打印Chessman模块的所有属性
    print(f"\nChessman模块的所有属性:")
    for attr in dir(Chessman):
        if not attr.startswith('_'):
            print(f"  {attr}: {getattr(Chessman, attr)}")
except Exception as e:
    print(f"从Chessman模块导入失败: {e}")