"""
ComfyUI 按索引读取文本行插件
功能：从多行文本中按指定索引读取单行内容，并独立输出文本总行数
作者：辅助开发
适用：ComfyUI 任意版本
"""
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

class IndexLineReader:
    """按索引读取多行文本中的指定行，并返回总行数"""
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "多行文本": (
                    "STRING", 
                    {
                        "multiline": True,
                        "default": "第1行提示词\n第2行提示词\n第3行提示词",
                        "placeholder": "请粘贴你的多行提示词，每行一条"
                    }
                ),
                "行索引": (
                    "INT", 
                    {
                        "default": 0,
                        "min": 0,
                        "max": 9999,
                        "step": 1,
                        "tooltip": "要读取的行索引（结合索引起始值使用）"
                    }
                ),
                "索引起始值": (
                    ["0", "1"], 
                    {
                        "default": "0",
                        "tooltip": "索引从0开始（编程习惯）或从1开始（日常计数习惯）"
                    }
                ),
            },
            "optional": {
                "去除首尾空格": (
                    "BOOLEAN",
                    {
                        "default": True,
                        "tooltip": "是否自动去除每行文本的首尾空格/换行符"
                    }
                )
            }
        }

    # 双输出端口：选中的文本行 + 文本总行数
    RETURN_TYPES = ("STRING", "INT")
    RETURN_NAMES = ("选中的文本行", "文本总行数")
    FUNCTION = "read_line_by_index"
    CATEGORY = "文本处理/按索引读行"

    def read_line_by_index(self, 多行文本, 行索引, 索引起始值, 去除首尾空格=True):
        # 分割并处理文本行
        lines = 多行文本.split("\n")
        processed_lines = []
        for line in lines:
            if 去除首尾空格:
                line = line.strip()
            if line or not 去除首尾空格:
                processed_lines.append(line)
        
        # 计算总行数
        总行数 = len(processed_lines)
        
        # 转换索引
        target_index = 行索引
        if 索引起始值 == "1":
            target_index = 行索引 - 1
        
        # 检查索引越界
        if 总行数 == 0:
            选中行 = "错误：输入文本为空"
        elif target_index < 0 or target_index >= 总行数:
            选中行 = f"错误：索引越界！文本共{总行数}行，有效索引范围：0~{总行数-1}（或1~{总行数}）"
        else:
            选中行 = processed_lines[target_index]
        
        # 返回双结果
        return (选中行, 总行数)

# 节点注册
NODE_CLASS_MAPPINGS = {
    "IndexLineReader": IndexLineReader
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "IndexLineReader": "按索引读取文本行 📝"
}

__version__ = "1.2.0"
__author__ = "ComfyUI辅助开发"