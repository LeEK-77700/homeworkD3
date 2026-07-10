import os,shutil
from pathlib import Path
from .rules import get_category

def get_unique(target_dir,filename):
    name,ext=os.path.splitext(filename)
    new=filename
    n=1
    while (target_dir/new).exists():
        new=f"{name}_{n}{ext}"
        n+=1
    return new

def generate_plan(source,target):
    plan=[]
    sp=Path(source)
    if not sp.exists():
        print("源目录不存在")
        return plan
    for f in sp.iterdir():
        if f.is_file():
            cat=get_category(f.name)
            dest=Path(target)/cat
            plan.append({'src':str(f),'dest':str(dest/f.name),'cat':cat,'name':f.name})
    return plan

def execute_plan(plan,mode='copy'):
    if not plan:
        return {},{}
    stats={}
    details=[]
    for item in plan:
        dest=Path(item['dest'])
        dest.parent.mkdir(parents=True,exist_ok=True)
        new_name=get_unique(dest.parent,item['name'])
        final_dest=dest.parent/new_name
        if mode=='copy':
            shutil.copy2(Path(item['src']),final_dest)
        else:
            shutil.move(Path(item['src']),final_dest)
        cat=item['cat']
        stats[cat]=stats.get(cat,0)+1
        details.append(f"{item['src']}->{final_dest}")
    return stats,details