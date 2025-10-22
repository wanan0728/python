# # 包：目录+__init__.py（3.3+命名空间包可无）
# # 示例1：创建基本包结构
# # my_package/
# # ├── __init__.py
# # ├── module1.py
# # └── module2.py
#
# # 示例2：__init__.py 文件内容
# # 可以留空，也可以包含初始化代码或定义__all__
# print("my_package 初始化")
#
# # 定义可以被导入的模块
# __all__ = ['module1', 'module2']
#
# # 示例3：从包中导入模块
# import my_package.module1
# from my_package import module2
#
# # 示例4：相对导入（在包内部使用）
# # 在 module1.py 中:
# # from . import module2
# # from .. import parent_package_module
#
# # 示例5：创建子包
# # my_package/
# # ├── __init__.py
# # ├── subpackage/
# # │   ├── __init__.py
# # │   └── submodule.py
# # └── module1.py
#
# # 示例6：从子包导入
# from my_package.subpackage import submodule
#
# # 示例7：命名空间包（Python 3.3+）
# # 不需要__init__.py文件，只需在sys.path中的不同目录有相同包名
# # 例如：
# # path1/
# # └── my_namespace_pkg/
# #     └── module1.py
# # path2/
# # └── my_namespace_pkg/
# #     └── module2.py
# # 导入时会自动合并