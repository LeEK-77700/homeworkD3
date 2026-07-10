KEYWORDS={'homework':['作业','练习','实验','任务']}
EXTS={
    'slides':['.ppt','.pptx','.key'],
    'code':['.py','.ipynb','.c','.cpp','.java'],
    'data':['.csv','.xlsx','.json'],
    'documents':['.pdf','.doc','.docx','.txt','.md'],
    'images':['.png','.jpg','.jpeg','.gif']
}

def get_category(filename):
    import os
    for cat,words in KEYWORDS.items():
        for w in words:
            if w in filename:
                return cat
    ext=os.path.splitext(filename)[1].lower()
    for cat,exts in EXTS.items():
        if ext in exts:
            return cat
    return 'others'