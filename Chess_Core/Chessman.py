# coding:utf-8
# 向后兼容模块 - 支持 Chessman.Rook 语法

from types import ModuleType
import sys

# 首先导入所有需要的内容
from .chess_pieces import (
    Chessman as _Chessman,
    Rook as _Rook,
    Knight as _Knight,
    Cannon as _Cannon,
    Mandarin as _Mandarin,
    Elephant as _Elephant,
    Pawn as _Pawn,
    King as _King,
    num_between as _num_between,
    creat_points as _creat_points,
)

# 导出到模块命名空间，支持 from Chessman import *
Chessman = _Chessman
Rook = _Rook
Knight = _Knight
Cannon = _Cannon
Mandarin = _Mandarin
Elephant = _Elephant
Pawn = _Pawn
King = _King
num_between = _num_between
creat_points = _creat_points

__all__ = [
    'Chessman',
    'Rook',
    'Knight',
    'Cannon',
    'Mandarin',
    'Elephant',
    'Pawn',
    'King',
    'num_between',
    'creat_points',
]

# 创建一个自定义模块类来支持 Chessman.Rook 语法
class _ChessmanModule(ModuleType):
    def __init__(self):
        super().__init__(__name__)
        # 复制所有全局变量
        self.__dict__.update(globals())
        
    # 支持 Chessman.Rook 等属性访问
    Chessman = _Chessman
    Rook = _Rook
    Knight = _Knight
    Cannon = _Cannon
    Mandarin = _Mandarin
    Elephant = _Elephant
    Pawn = _Pawn
    King = _King
    
    @staticmethod
    def num_between(max_num, min_num, current):
        return _num_between(max_num, min_num, current)
    
    @staticmethod
    def creat_points(list_points, list_vs, list_hs):
        return _creat_points(list_points, list_vs, list_hs)

# 保存原始模块引用
_old_module = sys.modules[__name__]

# 创建并注册新模块
_new_module = _ChessmanModule()
_new_module.__file__ = __file__
_new_module.__all__ = __all__

sys.modules[__name__] = _new_module
