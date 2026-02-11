# 地层分层字典可视化编辑工具

一个用于可视化编辑和管理地层分层数据的 Web 应用程序。

## 功能特点

- 📊 可视化展示地层分层数据
- ✏️ 交互式编辑地层信息
- 📁 支持 CSV 文件导入导出
- 🎨 直观的用户界面
- 🔄 实时数据更新

## 快速开始

### 1. 安装依赖

```bash
# 使用 pip
pip install flask pandas

# 或使用 uv（推荐）
uv sync
```

### 2. 运行程序

使用主程序 `main.py` 启动应用：

```bash
# 基本用法（使用默认地层分层文件）
python main.py -d stratigraphic_depth_statistics.csv

# 指定地层分层文件
python main.py -d stratigraphic_depth_statistics.csv -s 地层分层.csv

# 使用绝对路径
python main.py -d C:/data/my_data.csv -s C:/data/my_stratigraphy.csv

# 启用调试模式
python main.py -d stratigraphic_depth_statistics.csv --debug

# 自定义服务器地址和端口
python main.py -d stratigraphic_depth_statistics.csv --host 0.0.0.0 --port 8080
```

### 3. 访问应用

程序启动后会自动打开浏览器，访问地址：`http://127.0.0.1:5000`

## 命令行参数

| 参数 | 简写 | 说明 | 必选 | 默认值 |
|------|------|------|------|--------|
| `--data` | `-d` | 数据文件路径（CSV格式） | ✅ | - |
| `--stratigraphy` | `-s` | 地层分层文件路径（CSV格式） | ❌ | `地层分层.csv` |
| `--host` | - | 服务器地址 | ❌ | `127.0.0.1` |
| `--port` | - | 服务器端口 | ❌ | `5000` |
| `--debug` | - | 启用调试模式 | ❌ | `False` |
| `--help` | `-h` | 显示帮助信息 | ❌ | - |

## 文件格式要求

### 数据文件格式

数据文件必须包含以下列：

| 列名 | 说明 | 示例 |
|------|------|------|
| `地层名称` | 地层的名称 | `沙溪庙组` |
| `所属层位` | 地层所属的层位 | `沙溪庙组` |
| `顶界所处位置（0~1）` | 顶界位置（0-1之间的小数） | `0` |
| `底界所处位置（0~1）` | 底界位置（0-1之间的小数） | `1` |

示例：
```csv
地层名称,所属层位,顶界所处位置（0~1）,底界所处位置（0~1）
沙溪庙zu,沙溪庙组,0,1
沙二段,沙溪庙组,0,0.5
凉下段,凉高山组,0.5,1
```

### 地层分层文件格式

地层分层文件必须包含以下列：

| 列名 | 说明 | 示例 |
|------|------|------|
| `序号` | 地层序号 | `1` |
| `地层信息` | 地层名称 | `沙溪庙组` |

示例：
```csv
序号,地层信息
1,沙溪庙组
2,凉高山组
3,自流井组
```

## 项目结构

```
redo2app/
├── main.py                              # 主程序入口
├── scripts/
│   └── start_server.py                  # Flask 服务器
├── assets/
│   ├── stratigraphic_visualizer.html    # 前端页面
│   ├── stratigraphic_interactions.js    # 交互逻辑
│   └── stratigraphic_styles.css         # 样式文件
├── uploads/                             # 上传文件目录（自动创建）
├── stratigraphic_depth_statistics.csv   # 示例数据文件
├── 地层分层.csv                          # 默认地层分层文件
└── README.md                            # 本文件
```

## 使用说明

1. **启动程序**：使用 `main.py` 启动应用，指定数据文件路径
2. **加载数据**：程序会自动加载指定的数据文件和地层分层文件
3. **编辑数据**：在 Web 界面中可视化编辑地层信息
4. **导出数据**：编辑完成后可以导出为 CSV 文件

## 注意事项

- 数据文件路径为必选参数
- 地层分层文件路径为可选参数，默认使用项目根目录下的 `地层分层.csv`
- 支持相对路径和绝对路径
- 相对路径基于项目根目录解析
- 导出的文件会保存在 `uploads/` 目录下

## 故障排除

### 问题：文件路径错误

**解决方案**：
- 确保文件路径正确
- 使用绝对路径或相对于项目根目录的相对路径
- 检查文件是否存在

### 问题：端口被占用

**解决方案**：
```bash
# 使用不同的端口
python main.py -d stratigraphic_depth_statistics.csv --port 8080
```

### 问题：浏览器未自动打开

**解决方案**：
- 手动访问 `http://127.0.0.1:5000`
- 检查防火墙设置

## 许可证

MIT License
