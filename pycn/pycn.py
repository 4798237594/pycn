"""{加载库}"""
from colorama import Fore, Style
import colorama
import sys
import time
import os
import random
import datetime 
import warnings
def pycn():
    """PyCN 中文编程环境主入口函数 
    
    功能：
    - 初始化中文Python交互式解释器环境
    - 加载字符替换规则（支持中文关键字/符号转英文）
    - 启动REPL循环，支持两种模式：
      * 标准模式（>>>）：执行转换后的Python代码
      * CMD模式（System32>）：直接执行系统命令
    
    特性：
    1. 自动处理中文标点（如“：”→“:”） 
    2. 内置400+中文关键字映射（如"定义"→"def"）
    3. 支持.pycn文件编译执行 
    4. 提供中文错误信息本地化
    
    版本：
    v1.3 (2026-02-15) 当前版本支持：
    - 多行代码块输入（自动缩进处理）
    - 测试版API开关（时间/文件操作等）
    - 动态库管理功能
    
    示例：
    >>> import pycn
    >>> pycn.pycn()  # 启动交互环境 
    >>> 定义 测试():  # 将自动转换为 def test():
    ...     写("你好世界")  # 转换为 print()
    """

    warnings.filterwarnings("ignore")
    colorama.init() 

    feed = False
    load = ""
    cmds = False

    """{显示标题}"""
    for i in range(27):
        sleep = round(random.uniform(0.001,  0.05), 2)
        time.sleep(sleep)
        os.system("cls" if os.name == "nt" else "clear")

        if i == 0:
            times = 1
            loads = 0

        if i == times :
            times += 1
            load = load + "█"
            loads += 4

        if i == 26:
            load = "v1.3  　█输入“帮助(\"全部\")”可查看翻译█　　2026"

        print(Fore.LIGHTGREEN_EX + "〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓")
        print("████　  █　　　　█　█████　██　　　█")
        print("█　　　█　  █　　█　　█　　　　　█　█　　█")
        print("█　　　█　 　 ██　　  █　　　　  █　█　　█")
        print("████　　　   █　　　 █　　　　  █　　█　█")
        print("█　　　　　　　 █　　　 █　　　　  █　　█　█")
        print("█　　　　　　   █　　　 █　　　　  █　　　██")
        print("█　　　　　　　 █　　　 █████  █　　　██")
        print("〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓")
        print(load)
        print("〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓" + Style.RESET_ALL)

        if i < 26:
            print(f"{Fore.LIGHTGREEN_EX}加载中……{loads}%{Style.RESET_ALL}")
    """{自定义错误}"""
    class 测试版api错误(Exception):
        def __init__(self):
            super().__init__("未开启测试版api，请使用\"api(真)\"以启用。")
    """{定义特殊命令}"""
    def api(var):
        global 测试版api
        if var:
            测试版api = True
            print(f"{Fore.LIGHTYELLOW_EX}警告：测试版内容可能会有错误。{Style.RESET_ALL}")
        else:
            测试版api = False
    def 时间(times):
        print(f"{Fore.LIGHTYELLOW_EX}警告：此内容为测试版内容，可能会有错误。{Style.RESET_ALL}")
        if not 测试版api:
            raise 测试版api错误()
        now = datetime.datetime.now() 
        
        '''基础时间组件'''
        year = now.year  
        month = now.month  
        day = now.day  
        hour = now.hour  
        minute = now.minute  
        second = now.second  
        microsecond = now.microsecond  
    
        '''扩展信息'''
        century = (year + 99) // 100 
        quarter = (month - 1) // 3 + 1 
        weekday_iso = now.isoweekday()
        
        '''星期名称映射'''
        weekdays_cn = ["", "一", "二", "三", "四", "五", "六", "日"]
        weekdays_en = ["", " Monday ", " Tuesday ", " Wednesday ", 
                    " Thursday ", " Friday ", " Saturday ", " Sunday "]
    
        '''配置标志''' 
        use_chinese = 'c' in times 
        include_all = 'a' in times 
        if include_all:
            times += "ymdhisf"  # 展开为完整时间 
    
        components = []
    
        """===== 构建每部分的内容 =====""" 
    
        def add_part(value, unit_en='', unit_cn=''):
            part = str(value)
            if use_chinese:
                part += unit_cn 
            else:
                if unit_en:
                    part += unit_en 
            components.append(part) 
    
        '''世纪'''
        if 'e' in times:
            add_part(century, ' ', '世纪')
    
        '''年'''
        if 'y' in times:
            add_part(f"{year:04d}", '-', '年')
    
        '''季度'''
        if 'q' in times:
            add_part(quarter, ' ', '季度')
    
        '''月'''
        if 'm' in times:
            if use_chinese:
                add_part(f"{month:02d}", '', '月')
            else:
                sep = '-' if 'd' in times else ''
                add_part(f"{month:02d}", sep)
    
        '''日'''
        if 'd' in times:
            if use_chinese:
                add_part(f"{day:02d}", '', '日')
            else:
                sep = ' ' if any(ch in times for ch in 'his') else ''
                add_part(f"{day:02d}", sep)
    
        '''小时'''
        if 'h' in times:
            if use_chinese:
                add_part(f"{hour:02d}", '', '点')
            else:
                sep = ':' if 'i' in times else ''
                add_part(f"{hour:02d}", sep)
    
        '''分钟'''
        if 'i' in times:
            if use_chinese:
                add_part(f"{minute:02d}", '', '分')
            else:
                sep = ':' if 's' in times else ''
                add_part(f"{minute:02d}", sep)
    
        '''秒'''
        if 's' in times:
            if use_chinese:
                add_part(f"{second:02d}", '', '秒')
            else:
                sep = '.' if 'f' in times else ''
                add_part(f"{second:02d}", sep)
    
        '''微秒'''
        if 'f' in times:
            part = str(microsecond).ljust(6, '0')  # 补齐6位 
            if use_chinese:
                components.append(part  + "微秒")
            else:
                components.append(part)

        '''星期'''
        if 'w' in times:
            weekday = weekdays_cn[weekday_iso] if use_chinese else weekdays_en[weekday_iso]
            if use_chinese:
                components.append(f" 星期{weekday}")
            else:
                components.append(weekday) 
    
        """===== 组合结果 & 清理分隔符 ====="""
    
        result = ''.join(components).strip()
    
        """如果没有任何有效内容，则退化到完整 datetime 输出""" 
        if not result or all(r in '-:. ' for r in result):
            result = now.strftime("%Y-%m-%d  %H:%M:%S.%f")
    
        print(result)  
        
    def 启动文件(文件名):
        if not 测试版api:
            raise 测试版api错误()
        print(f"{Fore.LIGHTYELLOW_EX}警告：此内容为测试版内容，可能会有错误。{Style.RESET_ALL}")
        if not 文件名.endswith(".pycn"):
            文件名 += ".pycn"
        try:
            with open(文件名, "r", encoding="utf-8") as file:
                内容 = file.read()  
                代码 = 替换代码(内容)
                try:
                    exec(代码)
                except Exception as e:
                    print(f"执行错误: {e}")
        except FileNotFoundError:
            print(f"错误: 文件 {文件名} 未找到")

    def 库():
        if not 测试版api:
            raise 测试版api错误()
        print(f"{Fore.LIGHTYELLOW_EX}警告：此内容为测试版内容，可能会有错误。{Style.RESET_ALL}")
        global feed
        print("已导入的库：")
        排除列表 = {"_bisect", "_random", "_sha512", "bisect", "math", "random", "_distutils_hack", "sys", "builtins", "_frozen_importlib", "_collections", "_weakrefset","_signal", "encodings", "io", "abc", "posix", "_thread", "_weakref", "_codecs", "_sre","_stat", "_locale", "marshal", "zipimport", "time", "_datetime", "_frozen_importlib_external","_imp", "_warnings", "_io", "os", "site", "errno", "stat", "_stat", "_collections_abc","genericpath", "posixpath", "_bootlocale", "_sitebuiltins", "types", "codecs", "_codecs","encodings.aliases",  "encodings.utf_8",  "encodings.latin_1",  "_weakrefset", "collections","_collections", "_weakref", "functools", "_functools", "reprlib", "_reprlib", "operator","_operator", "keyword", "heapq", "_heapq", "itertools", "_itertools", "weakref", "_weakref","collections.abc",  "_collections_abc", "warnings", "_warnings", "re", "_re", "sre_compile","_sre", "sre_parse", "_sre", "sre_constants", "_sre", "enum", "_enum", "colorama","colorama.initialise",  "colorama.ansitowin32",  "colorama.win32",  "colorama.ansi", "colorama.winterm",  "colorama.win32",  "colorama.ansitowin32",  "colorama.winterm", "colorama.ansi",  "__main__", "_abc", "_codecs_cn", "_ctypes", "_multibytecodec", "_struct","atexit", "contextlib", "copyreg", "ctypes", "ctypes._endian", "encodings.gbk",  "nt","ntpath", "os.path",  "struct", "unicodedata", "winreg", "ctypes.wintypes",  "msvcrt"}

        '''获取所有非排除且有效的模块名'''
        已导入模块 = [
            模块名 for 模块名 in sorted(sys.modules) 
            if 模块名 not in 排除列表 and sys.modules[ 模块名] is not None
        ]
    
        if not 已导入模块:
            print("无")
        else:
            for 模块名 in 已导入模块:
                print(模块名 + ", ", end = "")
                feed = True

    def 安装(install):
        if not 测试版api:
            raise 测试版api错误()
        print(f"{Fore.LIGHTYELLOW_EX}警告：此内容为测试版内容，可能会有错误。{Style.RESET_ALL}")
        try:
            print(f"{Fore.LIGHTGREEN_EX}安装开始{Style.RESET_ALL}")
            os.system(f"pip  install {install}")
            print(f"{Fore.LIGHTGREEN_EX}安装结束{Style.RESET_ALL}")
        except:
            print("安装失败，请检查库名是否正确")

    def 版本(版本号) :
        if 版本号 == "全部":
            print("历代版本：\n    1.0\n    1.1")
        else:
            if 版本号 == 1.0:
                print("初代版本，无提示")
            elif 版本号 ==1.1:
                print("添加了查询版本（版本(版本号)）和安装库（安装(库名)）功能")
            elif 版本号 == 1.2:
                print("版本 1.2：支持中文字符到英文字符的自动转换，提升兼容性。")
            elif 版本号 == 1.3:
                print("版本 1.3：支持.pycn文件编译并转换为.py文件以及清屏指令。")
            else:
                print("未知版本号，请输入正确的版本号或“全部”查看历史版本。")

    def 你好():
        if not 测试版api:
            raise 测试版api错误()
        print(f"{Fore.LIGHTYELLOW_EX}警告：此内容为测试版内容，可能会有错误。{Style.RESET_ALL}")
        print(Fore.LIGHTGREEN_EX + "〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓")
        print("████　  █　　　　█　█████　██　　　█")
        print("█　　　█　  █　　█　　█　　　　　█　█　　█")
        print("█　　　█　 　 ██　　  █　　　　  █　█　　█")
        print("████　　　   █　　　 █　　　　  █　　█　█")
        print("█　　　　　　　 █　　　 █　　　　  █　　█　█")
        print("█　　　　　　   █　　　 █　　　　  █　　　██")
        print("█　　　　　　　 █　　　 █████  █　　　██")
        print("〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓")
        print("v1.3  　█输入“帮助(\"全部\")”可查看翻译█　　2026")
        print("〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓〓" + Style.RESET_ALL)

    def 编译(文件):
        if not 测试版api:
            raise 测试版api错误()
        print(f"{Fore.LIGHTYELLOW_EX}警告：此内容为测试版内容，可能会有错误。{Style.RESET_ALL}")
        try:
            添加 = 文件.endswith(".pycn")
            if not 添加:
                文件 = 文件 + ".pycn"
            名称, 扩展名 = os.path.splitext( 文件)
            新文件 = 名称 + 扩展名[:-2]

            if 文件 != 新文件:
                os.rename(文件, 新文件)
                文件 = 新文件

            with open(文件, 'r', encoding='utf-8') as 文本:
                内容行数 = 文本.readlines() 

            with open(文件, 'w', encoding='utf-8') as 文本:
                for 行 in 内容行数:
                    本文本 = 行.strip()
                    一文本 = 替换代码(本文本)
                    文本.write(一文本 + '\n')
            print("编译完成！")
            
        except:
            print(f"错误！请检查文件是否存在或逻辑是否正确！")

    def 清屏():
        if not 测试版api:
            raise 测试版api错误()
        print(f"{Fore.LIGHTYELLOW_EX}警告：此内容为测试版内容，可能会有错误。{Style.RESET_ALL}")
        os.system("cls" if os.name == "nt" else "clear")
        你好()
    
    """{定义全局变量和帮助}"""
    global replacements
    replacements = {
        "如果": "if",
        "又如果": "elif",
        "否则": "else",
        "写": "print",
        "定义": "def",
        "循环": "for",
        "当": "while",
        "返回": "return",
        "导入": "import",
        "从": "from",
        "作为": "as",
        "真": "True",
        "假": "False",
        "空": "None",
        "且": "and",
        "或": "or",
        "非": "not",
        "尝试": "try",
        "捕获": "except",
        "最终": "finally",
        "引发": "raise",
        "断言": "assert",
        "类": "class",
        "跳出": "break",
        "继续": "continue",
        "全局": "global",
        "删除": "del",
        "通过": "pass",
        "是": "is",
        "在": "in",
        "不": "not",
        "输入": "input",
        "长度": "len",
        "范围": "range",
        "类型": "type",
        "整数": "int",
        "浮点数": "float",
        "字符串": "str",
        "列表": "list",
        "字典": "dict",
        "集合": "set",
        "元组": "tuple",
        "打开": "open",
        "读取": "read",
        "写入": "write",
        "关闭": "close"
    }
    
    char_replacements = [
        ("’", "'"),      # 单引号内的单引号不替换
        ('”', '"'),      # 双引号内的双引号不替换  
        ("“", '"'),      # 单引号内的单引号不替换
        ('‘', "'"),      # 双引号内的双引号不替换  
        ("（", "("),     # 括号 
        ("）", ")"),     # 括号
        ("：", ":"),     # 冒号 
        ("【", "["),     # 方括号
        ("】", "]"),     # 方括号
        ("！", "!"),     # 感叹号 
        ("《", "<"),     # 小于号 
        ("》", ">"),     # 大于号
        ("，", ","),     # 逗号
        ("。", "."),     # 句号
        ("·", "`"),     # 反引号
        ("…", "^")      # 脱字符
    ]
    
    def 帮助(bangzhu):
        global replacements
        """如果参数是中文关键字（无论是否加引号），自动转换为对应的英文关键字"""
        if bangzhu in replacements:
            bangzhu = replacements[bangzhu]
        elif isinstance(bangzhu, str) and bangzhu.strip("'") in replacements:
            bangzhu = replacements[bangzhu.strip("'")] 
    
        if bangzhu == "全部":
            for 中文, 英文 in replacements.items():  
                print(f"{中文} = {英文}")
            print("启动文件")
            print("新文件")
            print("库")
            print("安装")
        elif bangzhu in replacements.values():  
            """英文关键字的帮助信息 """
            help_messages = {
                "if": (
                    "如果 (if)",
                    "if 语句用于条件判断，根据布尔表达式的值来决定是否执行相应的代码块。",
                    "它是程序逻辑控制的基础，允许程序根据不同的条件执行不同的分支。",
                    "if 语句可以单独使用，也可以与 elif 和 else 配合使用，形成完整的条件判断结构。",
                    "当条件表达式为 True 时，执行 if 下面的代码块；为 False 时，则跳过该代码块。"
                ),
                "elif": (
                    "又如果 (elif)",
                    "elif 是 “else if” 的缩写，用于在 if 语句中添加多个条件判断。",
                    "当 if 语句的条件为 False 时，程序会依次检查每个 elif 语句的条件，直到找到第一个为 True 的条件并执行相应的代码块。",
                    "如果所有的条件都为 False，则执行 else 语句（如果存在）。",
                    "elif 使得程序能够处理多种不同的情况，提高了代码的灵活性和可读性。"
                ),
                "else": (
                    "否则 (else)",
                    "else 语句与 if 或 elif 配合使用，当所有的 if 和 elif 条件都不满足时，执行 else 代码块。",
                    "else 语句不需要条件表达式，它是一个默认的执行分支。",
                    "在循环结构中，else 也有特殊用途：当循环正常结束（不是通过 break 语句中断）时，会执行 else 代码块。",
                    "这使得 else 成为处理程序默认行为的重要工具。"
                ),
                "print": (
                    "写 (print)",
                    "print() 函数用于向标准输出（通常是控制台）打印文本和变量值。",
                    "它可以接受多个参数，自动在参数间添加空格，并在末尾添加换行符。",
                    "print 函数支持格式化输出，是调试和用户交互的重要工具。"
                ),
                "def": (
                    "定义 (def)",
                    "def 关键字用于定义函数，是 Python 中创建可重用代码块的基础。",
                    "通过 def 可以将一段相关的代码组织在一起，给它一个名称，并定义需要的参数。",
                    "函数可以接受输入参数，执行特定的操作，并返回结果。",
                    "使用函数可以提高代码的模块化程度，减少重复代码，使程序更易于维护和理解。"
                ),
                "for": (
                    "循环 (for)",
                    "for 循环用于遍历序列（如列表、元组、字符串）或其他可迭代对象。",
                    "它会依次取出序列中的每个元素，并对每个元素执行相应的操作。",
                    "for 循环通常与 range() 函数配合使用来创建计数循环，也可以直接遍历容器中的元素。",
                    "for 循环的语法简洁明了，是 Python 中最常用的循环结构之一。"
                ),
                "while": (
                    "当 (while)",
                    "while 循环在条件为 True 时重复执行代码块。",
                    "与 for 循环不同，while 循环基于条件判断而不是序列遍历。",
                    "只要条件表达式保持为 True，循环就会继续执行；当条件变为 False 时，循环结束。",
                    "while 循环适合处理不确定循环次数的情况，但需要注意避免无限循环的问题。"
                ),
                "return": (
                    "返回 (return)",
                    "return 语句用于从函数中返回值并结束函数的执行。",
                    "它可以返回任意类型的值，包括数字、字符串、列表、字典等，甚至可以返回函数或类。",
                    "如果函数中没有 return 语句，或者 return 语句后面没有表达式，则函数默认返回 None。",
                    "return 语句还可以用于提前退出函数，这在某些条件下很有用。"
                ),
                "import": (
                    "导入 (import)",
                    "import 语句用于导入模块，使得模块中定义的函数、类和变量可以在当前程序中使用。",
                    "Python 提供了丰富的标准库模块，同时用户也可以创建自己的模块。",
                    "通过 import 可以访问模块中的所有公共对象，这大大扩展了 Python 的功能，避免了重复造轮子。"
                ),
                "from": (
                    "从 (from)",
                    "from 语句与 import 配合使用，用于从模块中导入特定的对象。",
                    "与普通的 import 不同，from import 可以直接使用导入的对象，而不需要通过模块名前缀访问。",
                    "这使得代码更加简洁，但需要注意可能的命名冲突问题。"
                ),
                "as": (
                    "作为 (as)",
                    "as 关键字用于为导入的模块或对象指定别名。",
                    "当模块名过长或者与其他变量名冲突时，可以使用 as 来简化名称或避免冲突。",
                    "as 也可以用于异常处理中为捕获的异常指定变量名，提高代码的可读性。"
                ),
                "True": (
                    "真 (True)",
                    "True 是 Python 中的布尔值之一，表示逻辑真。",
                    "在条件判断中，除了 False、None、0、空字符串、空列表等被认为是假值外，其他值都被认为是真值。",
                    "True 在数值运算中等价于整数 1，可以参与数学计算。"
                ),
                "False": (
                    "假 (False)",
                    "False 是 Python 中的布尔值之一，表示逻辑假。",
                    "它是许多条件判断的默认值，如空列表、空字典、数字 0 等都会被解释为 False。",
                    "False 在数值运算中等价于整数 0。"
                ),
                "None": (
                    "空 (None)",
                    "None 是 Python 中表示空值的特殊常量。",
                    "它通常用于表示变量没有值或函数没有返回值。",
                    "None 是 NoneType 类型的唯一值，在条件判断中被视为 False。"
                ),
                "and": (
                    "且 (and)",
                    "and 是逻辑与运算符，用于连接两个布尔表达式。",
                    "只有当两个表达式都为 True 时，and 运算的结果才是 True；否则结果为 False。",
                    "and 运算符具有短路特性，如果第一个表达式为 False，则不会计算第二个表达式。"
                ),
                "or": (
                    "或 (or)",
                    "or 是逻辑或运算符，用于连接两个布尔表达式。",
                    "只要有一个表达式为 True，or 运算的结果就是 True；只有当两个表达式都为 False 时，结果才是 False。",
                    "or 运算符也具有短路特性，如果第一个表达式为 True，则不会计算第二个表达式。"
                ),
                "not": (
                    "非 (not)",
                    "not 是逻辑非运算符，用于对布尔表达式进行取反操作。",
                    "如果表达式为 True，则 not 运算结果为 False；如果表达式为 False，则结果为 True。",
                    "not 是一元运算符，优先级较高。"
                ),
                "try": (
                    "尝试 (try)",
                    "try 语句用于异常处理，包含可能引发异常的代码。",
                    "try 块中的代码会被执行，如果发生异常，则会跳转到相应的 except 块进行处理。",
                    "try 语句可以与 except、else、finally 配合使用，形成完整的异常处理机制。"
                ),
                "except": (
                    "捕获 (except)",
                    "except 语句与 try 配合使用，用于捕获和处理特定类型的异常。",
                    "可以指定要捕获的异常类型，也可以捕获所有异常。",
                    "except 块中的代码会在 try 块发生相应异常时执行，用于处理错误情况，防止程序崩溃。"
                ),
                "finally": (
                    "最终 (finally)",
                    "finally 语句总是会执行，无论 try 块中是否发生异常。",
                    "通常用于清理资源，如关闭文件、释放网络连接等。",
                    "finally 块在函数返回前也会执行，确保重要的清理代码能够运行。"
                ),
                "raise": (
                    "引发 (raise)",
                    "raise 语句用于主动引发异常。",
                    "可以引发内置异常或自定义异常，通常在检测到错误条件时使用。",
                    "raise 可以重新引发当前处理的异常，也可以引发新的异常。",
                    "这对于错误处理和程序调试很有用。"
                ),
                "assert": (
                    "断言 (assert)",
                    "assert 语句用于调试和测试，检查某个条件是否为真。",
                    "如果条件为 False，则会引发 AssertionError 异常。",
                    "assert 通常用于验证程序的假设条件，在生产环境中可以通过优化选项禁用。"
                ),
                "class": (
                    "类 (class)",
                    "class 关键字用于定义类，是面向对象编程的核心概念。",
                    "类是一种用户自定义的数据类型，它封装了数据（属性）和操作数据的方法。",
                    "通过类可以创建对象（实例），每个对象都具有类定义的属性和方法。",
                    "类支持继承、封装和多态等面向对象特性，使得代码更加结构化和可扩展。"
                ),
                "break": (
                    "跳出 (break)",
                    "break 语句用于立即终止当前循环（for 或 while）。",
                    "它会跳出最内层的循环，继续执行循环之后的代码。",
                    "break 通常与条件判断配合使用，在满足特定条件时提前退出循环。"
                ),
                "continue": (
                    "继续 (continue)",
                    "continue 语句用于跳过当前循环的剩余部分，直接进入下一次循环。",
                    "与 break 不同，continue 不会终止整个循环，只是跳过当前迭代。",
                    "continue 通常用于在特定条件下跳过某些不必要的处理。"
                ),
                "global": (
                    "全局 (global)",
                    "global 关键字用于在函数内部声明全局变量。",
                    "当需要在函数中修改全局变量时，必须使用 global 声明。",
                    "否则，函数内部对同名变量的赋值会被认为是创建局部变量。"
                ),
                "del": (
                    "删除 (del)",
                    "del 语句用于删除对象引用、列表元素、字典项等。",
                    "它不会直接删除对象本身，而是删除对对象的引用。",
                    "当对象没有其他引用时，Python 的垃圾回收机制会自动回收内存。"
                ),
                "pass": (
                    "通过 (pass)",
                    "pass 是一个空操作语句，它什么都不做，只是作为一个语法占位符。",
                    "当语法上需要一个语句但程序逻辑上不需要任何操作时，可以使用 pass。",
                    "常用于定义空函数、空类或在条件语句中预留代码位置。",
                    "pass 语句有助于保持代码结构的完整性，特别是在开发过程中。"
                ),
                "is": (
                    "是 (is)",
                    "is 运算符用于比较两个对象的身份（id），判断它们是否是同一个对象。",
                    "与 == 不同，is 比较的是对象的身份，而不是值。",
                    "对于 None、True、False 等单例对象，通常使用 is 进行比较。"
                ),
                "in": (
                    "在 (in)",
                    "in 运算符用于检查元素是否存在于序列中，如字符串、列表、元组、字典等。",
                    "对于字典，in 检查的是键是否存在。",
                    "in 运算符返回布尔值，是成员资格测试的重要工具。"
                ),
                "input": (
                    "输入 (input)",
                    "input() 函数用于从标准输入（通常是键盘）读取用户输入。",
                    "它会显示提示信息（可选），等待用户输入并按回车确认，然后返回用户输入的字符串。",
                    "input 是实现用户交互的基础函数。"
                ),
                "len": (
                    "长度 (len)",
                    "len() 函数返回对象的长度或元素个数。",
                    "适用于字符串、列表、元组、字典、集合等容器类型。",
                    "对于字符串，返回字符数；对于列表，返回元素个数；对于字典，返回键值对数量。"
                ),
                "range": (
                    "范围 (range)",
                    "range() 函数生成一个数字序列，常用于 for 循环中创建计数器。",
                    "可以指定起始值、结束值和步长。",
                    "range 对象是惰性求值的，只在需要时才生成数字，节省内存空间。"
                ),
                "type": (
                    "类型 (type)",
                    "type() 函数返回对象的类型信息。",
                    "可以用于检查变量的类型，也可以用于创建新的类（动态类型创建）。",
                    "在调试和类型检查中有重要作用。"
                ),
                "int": (
                    "整数 (int)",
                    "int() 函数用于将其他类型的数据转换为整数。",
                    "可以转换字符串、浮点数等类型。对于字符串，必须是有效的数字格式；对于浮点数，会截断小数部分。",
                    "还支持不同进制的数字转换。"
                ),
                "float": (
                    "浮点数 (float)",
                    "float() 函数用于将其他类型的数据转换为浮点数。",
                    "可以转换整数、字符串等类型。对于字符串，必须是有效的浮点数格式。",
                    "浮点数支持小数运算，但需要注意精度问题。"
                ),
                "str": (
                    "字符串 (str)",
                    "str() 函数用于将其他类型的数据转换为字符串。",
                    "几乎所有对象都可以转换为字符串表示。",
                    "对于数字，转换为相应的文本表示；对于列表、字典等，转换为格式化的字符串。"
                ),
                "list": (
                    "列表 (list)",
                    "list() 函数用于创建列表对象。",
                    "可以将其他可迭代对象（如字符串、元组、集合）转换为列表。",
                    "列表是可变的有序序列，支持索引、切片、添加、删除等操作。"
                ),
                "dict": (
                    "字典 (dict)",
                    "dict() 函数用于创建字典对象。",
                    "可以创建空字典，也可以从键值对序列创建字典。",
                    "字典是可变的键值对集合，支持快速的键查找操作。"
                ),
                "set": (
                    "集合 (set)",
                    "set() 函数用于创建集合对象。",
                    "可以将其他可迭代对象转换为集合，自动去除重复元素。",
                    "集合是无序的不重复元素集合，支持集合运算如并集、交集、差集等。"
                ),
                "tuple": (
                    "元组 (tuple)",
                    "tuple() 函数用于创建元组对象。",
                    "可以将其他可迭代对象转换为元组。",
                    "元组是不可变的有序序列，一旦创建就不能修改，适用于存储不需要改变的数据。"
                ),
                "open": (
                    "打开 (open)",
                    "open() 函数用于打开文件，返回文件对象。",
                    "可以指定文件名、打开模式（读、写、追加等）、编码方式等参数。",
                    "文件对象提供了读取、写入、关闭等方法，是文件操作的基础。"
                ),
                "read": (
                    "读取 (read)",
                    "read() 方法用于从文件对象中读取数据。",
                    "可以读取整个文件内容，也可以指定读取的字符数。",
                    "对于二进制文件，读取的是字节数据。读取操作会移动文件指针位置。"
                ),
                "write": (
                    "写入 (write)",
                    "write() 方法用于向文件对象中写入数据。",
                    "可以写入字符串或字节数据，具体取决于文件的打开模式。",
                    "写入操作会移动文件指针位置，可以覆盖或追加数据。"
                ),
                "close": (
                    "关闭 (close)",
                    "close() 方法用于关闭文件对象，释放系统资源。",
                    "关闭文件后，不能再进行读写操作。",
                    "在程序结束前应该关闭所有打开的文件，避免资源泄漏。使用 with 语句可以自动管理文件关闭。"
                )
            }
            for line in help_messages.get(bangzhu,   ["暂无详细帮助信息"]):
                print(line)
        elif bangzhu == "启动文件":
            print("启动文件（启动文件(文件名)）\n启动并执行指定的.pycn文件。\n自动添加.pycn扩展名（如需要），读取文件内容并执行。\n支持中文文件名和错误处理。")
        elif bangzhu == "新文件":
            print("新文件（新文件(文件名)）\n创建新的.pycn文件并逐行输入内容\n自动添加行号，输入“保存”结束编辑并保存文件\n支持中文文件名和实时文件写入")
        elif bangzhu == "库":
            print("库（库()）\n显示当前已导入的第三方库和用户导入的模块。\n自动过滤Python内置模块，只显示有意义的导入库。\n帮助用户了解当前程序的依赖情况。")
        elif bangzhu == "安装":
            print("安装（安装(库名称)）\n该函数通过调用系统命令安装Python库。\n安装失败时提示检查库名。\n使用时直接传入库名。")
        elif bangzhu == "时间":
            helps ="""
            根据输入代码返回格式化的时间字符串（打印输出）
        
            支持参数：
                a - 完整日期时间 (等同于 ymdhisf)
                c - 启用中文单位（年、月、日、点、分、秒等）
                e - 输出世纪 
                q - 输出季度 
                y - 年份 
                m - 月份  
                d - 日期 
                w - 星期
                h - 小时 
                i - 分钟 
                s - 秒 
                f - 微秒 
                
            示例：
                time("ymdw")    → 2025-04-05 Wednesday 
                time("cwd")     → 星期三 05日 
                time("aeyqmdhisfw") → 21世纪 2025年 第一季度 04月05日 Wednesday 14点30分25秒123456微秒 
            """
            print(helps)
        elif bangzhu == "清屏":
            print("清屏（清屏()）\n该函数可以将所有之前输入的函数隐藏。")
        elif bangzhu == "编译":
            print("编译（编译(文件名)）\n该函数可以将.pycn文件转换成.py文件而不影响运行")
        elif bangzhu == "你好":
            print("你好（你好()）\n打印一遍标题。")
        else:
            print(f"未知的帮助主题: {bangzhu}，请输入“全部”查看所有关键字")
    
    """{字符替换函数}"""
    def 替换字符(代码):
        """智能字符替换函数，避免替换引号内的内容，优先级：单引号 > 双引号 > 其他字符"""
        result = []
        i = 0
        n = len(代码)
        
        while i < n:
            char = 代码[i]
            # 处理单引号字符串 
            if char == "'":
                result.append(char) 
                i += 1
                # 查找单引号结束位置 
                while i < n:
                    if 代码[i] == "'":
                        # 检查是否是转义的单引号 
                        if i > 0 and 代码[i-1] == "\\":
                            result.append( 代码[i])
                            i += 1 
                        else:
                            result.append( 代码[i])
                            i += 1 
                            break
                    else:
                        result.append( 代码[i])
                        i += 1
            
            # 处理双引号字符串 
            elif char == '"':
                result.append(char) 
                i += 1
                # 查找双引号结束位置
                while i < n:
                    if 代码[i] == '"':
                        # 检查是否是转义的双引号
                        if i > 0 and 代码[i-1] == "\\":
                            result.append( 代码[i])
                            i += 1
                        else:
                            result.append( 代码[i])
                            i += 1
                            break 
                    else:
                        result.append( 代码[i])
                        i += 1 
            
            # 处理三引号字符串（多行字符串）
            elif i + 2 < n and 代码[i:i+3] in ("'''", '"""'):
                quote_type = 代码[i:i+3]
                result.append(quote_type) 
                i += 3 
                # 查找三引号结束位置 
                while i < n:
                    if i + 2 < n and 代码[i:i+3] == quote_type:
                        result.append( 代码[i:i+3])
                        i += 3 
                        break
                    else:
                        result.append( 代码[i])
                        i += 1
            
            # 处理注释 
            elif char == "#":
                # 注释直到行尾都不替换
                result.append(char) 
                i += 1 
                while i < n and 代码[i] != "\n":
                    result.append( 代码[i])
                    i += 1
            
            # 替换其他字符（不在引号内的）
            else:
                replaced = False
                for chinese, english in char_replacements:
                    if i + len(chinese) <= n and 代码[i:i+len(chinese)] == chinese:
                        result.append(english) 
                        i += len(chinese)
                        replaced = True 
                        break
                
                if not replaced:
                    result.append(char) 
                    i += 1
        
        return "".join(result)

    def 安全替换关键字(内容, replacements): 
        """仅替换非引号、非注释区域的关键字，避免误替换字符串、注释内容""" 
        result = [] 
        i = 0 
        n = len(内容) 
        # 状态标记 
        在单引号 = False 
        在双引号 = False 
        在三单引号 = False 
        在三双引号 = False 
        在注释 = False 
    
        while i < n: 
            # 优先处理三引号 
            if not 在单引号 and not 在双引号 and not 在注释 and i+2 < n: 
                if 内容[i:i+3] == "'''" and not 在三双引号: 
                    在三单引号 = not 在三单引号 
                    result.append(内容[i:i+3]) 
                    i +=3 
                    continue 
                elif 内容[i:i+3] == '"""' and not 在三单引号: 
                    在三双引号 = not 在三双引号 
                    result.append(内容[i:i+3]) 
                    i +=3 
                    continue 
            # 处理普通单引号 
            if not 在双引号 and not 在三单引号 and not 在三双引号 and not 在注释 and 内容[i] == "'": 
                在单引号 = not 在单引号 
                result.append(内容[i]) 
                i +=1 
                continue 
            # 处理普通双引号 
            if not 在单引号 and not 在三单引号 and not 在三双引号 and not 在注释 and 内容[i] == '"': 
                在双引号 = not 在双引号 
                result.append(内容[i]) 
                i +=1 
                continue 
            # 处理注释 
            if not 在单引号 and not 在双引号 and not 在三单引号 and not 在三双引号 and 内容[i] == '#': 
                在注释 = True 
                result.append(内容[i]) 
                i +=1 
                continue 
            # 换行结束注释状态 
            if 内容[i] == '\n': 
                在注释 = False 
                result.append(内容[i]) 
                i +=1 
                continue 
            # 处于引号/注释区间，直接追加字符不替换 
            if 在单引号 or 在双引号 or 在三单引号 or 在三双引号 or 在注释: 
                result.append(内容[i]) 
                i +=1 
                continue 
            # 代码区间，尝试匹配关键字（长关键字优先匹配，避免短关键字先匹配导致错误） 
            匹配到 = False 
            for 中文, 英文 in sorted(replacements.items(), key=lambda x: -len(x[0])): 
                if i + len(中文) <= n and 内容[i:i+len(中文)] == 中文: 
                    # 检查前后边界，避免替换变量名中包含的关键字片段 
                    前边界 = (i == 0) or (not 内容[i-1].isalpha() and 内容[i-1] not in '_') 
                    后边界 = (i + len(中文) == n) or (not 内容[i+len(中文)].isalpha() and 内容[i+len(中文)] not in '_') 
                    if 前边界 and 后边界: 
                        result.append(英文) 
                        i += len(中文) 
                        匹配到 = True 
                        break 
            if not 匹配到: 
                result.append(内容[i]) 
                i +=1 
        return ''.join(result) 
    
    """{重要区域}"""
    def 替换代码(代码): 
        global replacements 
        
        """处理帮助命令（特殊处理，不进行任何替换）""" 
        if 代码.strip().startswith("帮助(") and 代码.strip().endswith(")"): 
            return 代码  # 完全跳过所有替换 
        
        """先进行字符替换，再进行关键字替换""" 
        代码 = 替换字符(代码) 
        # 安全替换关键字，跳过字符串和注释 
        代码 = 安全替换关键字(代码, replacements) 
        
        return 代码 
    
    """{主循环}"""
    while True:
        if feed:
            print("\b\b  \b\b")
            feed = False
        try:
            shuru = input("C:\\Windows\\System32>" if cmds else ">>>")
        except:
            exit

        if shuru == "cmd":
            if cmds == False:
                cmds = True
                print(Fore.LIGHTGREEN_EX + "已启用cmd模式" + Style.RESET_ALL)
                continue

            elif cmds == True:
                cmds = False
                print(Fore.LIGHTGREEN_EX + "已禁用cmd模式" + Style.RESET_ALL)
                continue

        if not cmds:
            """处理帮助命令（特殊处理，不替换关键字）"""
            if shuru.startswith(" 帮助(") and shuru.endswith(")"):   
                参数 = shuru[3:-1].strip()  # 提取括号内的内容 
                帮助(参数)
                continue 
                
            """处理多行输入 """
            if shuru.endswith(":"):       
                lines = [shuru]
                while True:
                    next_line = input("... ")
                    """当用户输入空行时结束 """
                    if next_line.strip()  == "":
                        break 
                    """自动添加4空格缩进 """
                    lines.append("     " + next_line)
                shuru = "\n".join(lines)

            """进行代码替换"""
            shuru = 替换代码(shuru)

            try:
                """尝试执行表达式 """
                result = eval(shuru)
                if result is not None:
                    print(result)
            except SyntaxError as e:
                try:
                    """如果是语句而非表达式，使用exec """
                    exec(shuru)
                except Exception as e:
                    """错误信息本地化 """
                    error_translations = {
                        "name": "名称",
                        "is not defined": "未定义",
                        "invalid syntax": "无效语法",
                        "unexpected EOF while parsing": "解析时意外结束",
                        "expected an indented block": "需要缩进的代码块",
                        "unindent does not match any outer indentation level": "缩进不匹配",
                        "missing": "缺少",
                        "positional argument": "位置参数",
                        "keyword argument": "关键字参数",
                        "division by zero": "除以零错误",
                        "index out of range": "索引超出范围",
                        "KeyError": "键错误",
                        "AttributeError": "属性错误",
                        "ValueError": "值错误",
                        "TypeError": "类型错误",
                        "FileNotFoundError": "文件未找到",
                        "PermissionError": "权限被拒绝",
                        "SyntaxError": "语法错误",
                        "IndentationError": "缩进错误",
                        "ZeroDivisionError": "除以零错误",
                        "IndexError": "索引错误",
                        "ModuleNotFoundError": "模块未找到",
                        "RuntimeError": "运行时错误",
                        "KeyboardInterrupt": "键盘中断",
                        "SystemExit": "系统退出",
                        "Exception": "异常",
                        "BaseException": "基础异常",
                        "is not callable":"不可调用",
                        "string":"输入的代码", 
                        "line": "行", 
                        "Type": "类型", 
                        "None": "无", 
                        "int": "整数",
                        "float": "浮点数",
                        "complex": "复数",
                        "bool": "布尔值",
                        "NoneType": "空值",
                        "str": "字符串",
                        "list": "列表",
                        "tuple": "元组",
                        "dict": "字典",
                        "set": "集合",
                        "frozenset": "不可变集合",
                        "function": "函数",
                        "object": "对象",
                        "unsupported operand type(s) for +: ": "不支持的操作类型：", 
                        "and": "相加", 
                        "unmatched": "没有开头的"
                    }
                    
                    error_msg = str(e)
                    error_type = type(e).__name__
                    error_msg = error_msg.replace(error_type,  error_translations.get(error_type,  error_type))
                    
                    for eng, chn in error_translations.items():     
                        error_msg = error_msg.replace(eng,  chn)
                    
                    print(f"{Fore.LIGHTRED_EX}错误: {error_msg + Style.RESET_ALL}") 
            except Exception as e:
                error_translations = {
                    "name": "名称",
                    "is not defined": "未定义",
                    "invalid syntax": "无效语法",
                        "unexpected EOF while parsing": "解析时意外结束",
                        "expected an indented block": "需要缩进的代码块",
                        "unindent does not match any outer indentation level": "缩进不匹配",
                        "missing": "缺少",
                        "positional argument": "位置参数",
                        "keyword argument": "关键字参数",
                        "division by zero": "除以零错误",
                        "index out of range": "索引超出范围",
                        "KeyError": "键错误",
                        "AttributeError": "属性错误",
                        "ValueError": "值错误",
                        "TypeError": "类型错误",
                        "FileNotFoundError": "文件未找到",
                        "PermissionError": "权限被拒绝",
                        "SyntaxError": "语法错误",
                        "IndentationError": "缩进错误",
                        "ZeroDivisionError": "除以零错误",
                        "IndexError": "索引错误",
                        "ModuleNotFoundError": "模块未找到",
                        "RuntimeError": "运行时错误",
                        "KeyboardInterrupt": "键盘中断",
                        "SystemExit": "系统退出",
                        "Exception": "异常",
                        "BaseException": "基础异常",
                        "is not callable": "不可调用", 
                        "string":"输入的代码", 
                        "line": "行", 
                        "Type": "类型", 
                        "None": "无", 
                        "int": "整数",
                        "float": "浮点数",
                        "complex": "复数",
                        "bool": "布尔值",
                        "NoneType": "空值",
                        "str": "字符串",
                        "list": "列表",
                        "tuple": "元组",
                        "dict": "字典",
                        "set": "集合",
                        "frozenset": "不可变集合",
                        "function": "函数",
                        "object": "对象",
                        "unsupported operand type(s) for +: ": "不支持的操作类型：", 
                        "and": "相加", 
                        "unmatched": "没有开头的"
                }
                
                error_msg = str(e)
                error_type = type(e).__name__
                error_msg = error_msg.replace(error_type,  error_translations.get(error_type,  error_type))
                
                for eng, chn in error_translations.items():     
                    error_msg = error_msg.replace(eng,  chn)
                
                print(f"{Fore.LIGHTRED_EX}错误: {error_msg + Style.RESET_ALL}") 
        
        else:
            os.system(shuru)