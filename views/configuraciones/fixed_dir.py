def de_bug():
    import os
    import sys
    current_dir = os.path.dirname(os.path.abspath(__file__))
    src_dir = os.path.dirname(current_dir)
    project_root = os.path.dirname(src_dir)
    sys.path.insert(0, src_dir)
    sys.path.insert(0, project_root)
    return de_bug
de_bug()