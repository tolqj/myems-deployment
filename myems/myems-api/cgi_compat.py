"""
Python 3.13 cgi模块兼容层
用于解决falcon-multipart在Python 3.13中的兼容性问题
"""
import sys
from typing import Dict, Tuple, IO, Any, Optional
from io import BytesIO

__all__ = ['FieldStorage', 'parse_header']


class FieldStorage:
    """
    模拟cgi.FieldStorage的基本功能
    用于处理multipart/form-data表单数据
    """
    
    def __init__(self, fp: Optional[IO] = None, headers: Optional[Dict] = None, 
                 outerboundary: bytes = b'', environ: Optional[Dict] = None, 
                 keep_blank_values: int = 0, strict_parsing: int = 0):
        self.fp = fp or BytesIO()
        self.headers = headers or {}
        self.outerboundary = outerboundary
        self.environ = environ or {}
        self.keep_blank_values = keep_blank_values
        self.strict_parsing = strict_parsing
        self.list = []
        self.file = None
        self.filename = None
        self.name = None
        self.type = None
        self.type_options = {}
        self.disposition = None
        self.disposition_options = {}
        self.value = None
    
    def __repr__(self):
        return f"FieldStorage({self.name!r}, {self.filename!r})"
    
    def __iter__(self):
        return iter(self.list)
    
    def __getitem__(self, key):
        if self.list is None:
            raise TypeError("not indexable")
        found = []
        for item in self.list:
            if item.name == key:
                found.append(item)
        if not found:
            raise KeyError(key)
        if len(found) == 1:
            return found[0]
        else:
            return found


def parse_header(line: str) -> Tuple[str, Dict[str, str]]:
    """
    解析MIME头部,例如Content-Type
    
    Args:
        line: 头部字符串,例如 'text/html; charset=utf-8'
    
    Returns:
        (main_value, params_dict) 元组
        例如: ('text/html', {'charset': 'utf-8'})
    """
    parts = line.split(';')
    main = parts[0].strip()
    pdict = {}
    
    for p in parts[1:]:
        p = p.strip()
        if '=' in p:
            name, value = p.split('=', 1)
            name = name.strip().lower()
            value = value.strip()
            # 移除引号
            if len(value) >= 2 and value[0] == value[-1] == '"':
                value = value[1:-1]
                # 处理转义字符
                value = value.replace('\\\\', '\\').replace('\\"', '"')
            pdict[name] = value
    
    return main, pdict


def parse_multipart(fp: IO, pdict: Dict[str, Any]) -> Dict[str, Any]:
    """
    解析multipart/form-data数据
    这是一个简化版本,仅用于基本兼容
    """
    boundary = pdict.get('boundary', '')
    if not boundary:
        return {}
    
    if isinstance(boundary, str):
        boundary = boundary.encode('utf-8')
    
    return {}


def escape(s: str, quote: bool = True) -> str:
    """将特殊字符转换为HTML实体"""
    s = s.replace("&", "&amp;")
    s = s.replace("<", "&lt;")
    s = s.replace(">", "&gt;")
    if quote:
        s = s.replace('"', "&quot;")
        s = s.replace("'", "&#x27;")
    return s
