#课程资料整理器

## 功能说明
自动将指定目录中的课程资料按类型分类整理到不同文件夹。

## 使用方法
#预览整理计划
python main.py --source sample_materials --target organized_materials --dry-run

#执行整理
python main.py --source sample_materials --target organized_materials

#项目结构
course_materials_organizer/
├── main.py
├── course_organizer/
│   ├── __init__.py
│   ├── core.py
│   └── rules.py
└── sample_materials/
