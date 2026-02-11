#!/usr/bin/env python3
"""
地层分层字典可视化编辑工具 - 主程序

此脚本提供交互式界面，用于选择数据文件和地层分层文件，
然后启动 Flask 服务器和前端可视化界面。
"""

import os
import sys
import argparse
import subprocess
from pathlib import Path


def get_project_root():
    """获取项目根目录"""
    return Path(__file__).parent.absolute()


def resolve_path(filepath, base_dir=None):
    """
    解析文件路径，支持相对路径和绝对路径
    
    Args:
        filepath: 文件路径
        base_dir: 基准目录，默认为项目根目录
    
    Returns:
        解析后的绝对路径
    """
    if not filepath:
        return None
    
    filepath = Path(filepath)
    
    # 如果是绝对路径，直接返回
    if filepath.is_absolute():
        return filepath
    
    # 相对路径：基于基准目录（默认为项目根目录）
    if base_dir is None:
        base_dir = get_project_root()
    
    return (base_dir / filepath).resolve()


def validate_file(filepath, file_type="文件"):
    """
    验证文件是否存在
    
    Args:
        filepath: 文件路径
        file_type: 文件类型描述
    
    Returns:
        bool: 文件是否存在
    """
    if not filepath:
        print(f"❌ {file_type}路径为空")
        return False
    
    if not filepath.exists():
        print(f"❌ {file_type}不存在: {filepath}")
        return False
    
    if not filepath.is_file():
        print(f"❌ {file_type}不是有效文件: {filepath}")
        return False
    
    return True


def start_application(data_file, stratigraphy_file=None, host='127.0.0.1', port=5000, debug=False):
    """
    启动应用程序
    
    Args:
        data_file: 数据文件路径
        stratigraphy_file: 地层分层文件路径（可选）
        host: 服务器地址
        port: 服务器端口
        debug: 是否启用调试模式
    """
    project_root = get_project_root()
    server_script = project_root / 'scripts' / 'start_server.py'
    
    # 验证服务器脚本是否存在
    if not validate_file(server_script, "服务器脚本"):
        sys.exit(1)
    
    # 构建命令
    cmd = [sys.executable, str(server_script)]
    
    # 添加数据文件参数
    cmd.extend(['--data', str(data_file)])
    
    # 添加地层分层文件参数（如果提供）
    if stratigraphy_file:
        cmd.extend(['--stratigraphy', str(stratigraphy_file)])
    
    # 添加服务器配置参数
    cmd.extend(['--host', host, '--port', str(port)])
    
    if debug:
        cmd.append('--debug')
    
    print(f"\n🚀 启动地层分层字典可视化工具...")
    print(f"📂 数据文件: {data_file.name}")
    if stratigraphy_file:
        print(f"📂 地层分层文件: {stratigraphy_file.name}")
    else:
        print(f"📂 地层分层文件: 未指定（将使用默认顺序）")
    print(f"📍 服务地址: http://{host}:{port}")
    print(f"\n执行命令: {' '.join(cmd)}\n")
    
    try:
        # 启动服务器
        subprocess.run(cmd, check=True)
    except KeyboardInterrupt:
        print("\n\n👋 程序已停止")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ 启动失败: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ 发生错误: {e}")
        sys.exit(1)


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description='地层分层字典可视化编辑工具',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 使用默认地层分层文件
  python main.py -d stratigraphic_depth_statistics.csv
  
  # 指定地层分层文件
  python main.py -d stratigraphic_depth_statistics.csv -s 地层分层.csv
  
  # 使用绝对路径
  python main.py -d C:/data/my_data.csv -s C:/data/my_stratigraphy.csv
  
  # 启用调试模式
  python main.py -d stratigraphic_depth_statistics.csv --debug
        """
    )
    
    parser.add_argument('-d', '--data', required=True, 
                        help='数据文件路径（必选，CSV格式）')
    parser.add_argument('-s', '--stratigraphy', default='地层分层.csv',
                        help='地层分层文件路径（可选，默认: 地层分层.csv）')
    parser.add_argument('--host', default='127.0.0.1', 
                        help='服务器地址（默认: 127.0.0.1）')
    parser.add_argument('--port', type=int, default=5000, 
                        help='服务器端口（默认: 5000）')
    parser.add_argument('--debug', action='store_true', 
                        help='启用调试模式')
    
    args = parser.parse_args()
    
    # 解析数据文件路径
    data_file = resolve_path(args.data)
    if not validate_file(data_file, "数据文件"):
        sys.exit(1)
    
    # 解析地层分层文件路径
    stratigraphy_file = None
    if args.stratigraphy:
        stratigraphy_file = resolve_path(args.stratigraphy)
        if not validate_file(stratigraphy_file, "地层分层文件"):
            print("⚠️  地层分层文件无效，将以无参考模式启动")
            stratigraphy_file = None
    
    # 启动应用
    start_application(
        data_file=data_file,
        stratigraphy_file=stratigraphy_file,
        host=args.host,
        port=args.port,
        debug=args.debug
    )


if __name__ == '__main__':
    main()

