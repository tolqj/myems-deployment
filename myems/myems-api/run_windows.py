#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
MyEMS API 启动脚本 (Windows版本)
"""
import sys
import os

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == '__main__':
    try:
        from app import api
        import waitress
        
        host = '0.0.0.0'
        port = 8000
        
        print("=" * 60)
        print("MyEMS API 服务启动中...")
        print(f"监听地址: http://{host}:{port}")
        print("按 Ctrl+C 停止服务")
        print("=" * 60)
        
        waitress.serve(api, host=host, port=port, threads=4)
        
    except KeyboardInterrupt:
        print("\n服务已停止")
    except Exception as e:
        print(f"启动失败: {e}")
        import traceback
        traceback.print_exc()
