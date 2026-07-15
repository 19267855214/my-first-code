import os
import shutil
def get_available_filename(target_path):
    """
    如果目标路径已存在文件，返回一个不冲突的可用文件名（自动添加后缀 _1, _2...）
    
    参数:
        target_path (str): 目标文件的完整路径，如 /path/to/a.txt
    
    返回:
        str: 可用的文件完整路径，如 /path/to/a_1.txt
    """
    if not os.path.exists(target_path):
        return target_path
        
    # 分割路径、文件名和扩展名
    base_dir, full_name = os.path.split(target_path)
    name, ext = os.path.splitext(full_name)
    
    i = 1
    while True:
        # 拼接新的文件名，如 a_1.txt
        new_name = f"{name}_{i}{ext}"
        new_path = os.path.join(base_dir, new_name)
        if not os.path.exists(new_path):
            return new_path
        i += 1

def organize_files(target_dir, classified_files):
    """
    将文件分类整理到目标目录下的子文件夹中
    
    参数:
        target_dir (str): 目标根目录，如 /path/to/target
        classified_files (dict): 分类文件字典，格式为 {'.txt': ['/path/a.txt', ...]}
    """
    for ext, files in classified_files.items():
        # 确定子文件夹名称
        if ext == 'no_extension':
            folder_name = 'Others'
        else:
            folder_name = ext[1:].capitalize()  # .txt -> Txt
            
        # 创建子文件夹路径
        sub_folder = os.path.join(target_dir, folder_name)
        os.makedirs(sub_folder, exist_ok=True)
        
        # 处理每个文件
        for src_path in files:
            # 获取源文件名（不含路径）
            filename = os.path.basename(src_path)
            
            # 拼接初步的目标文件路径
            dst_path = os.path.join(sub_folder, filename)
            
            # 处理文件名冲突
            final_dst_path = get_available_filename(dst_path)
            
            # 移动文件
            shutil.move(src_path, final_dst_path)
def scan_and_classify(path):
    classify_file={}
    exit_no = os.path.exists(path)
    if not exit_no:
        print("The file is not exiting!")
        return {}
    try:
        with os.scandir(path) as entries:
            for entry in entries:
                if entry.is_dir():
                    continue
                _,ext = os.path.splitext(entry.name)
                if ext:
                    classify_file.setdefault(ext,[]).append(entry.path)
                else:
                    classify_file.setdefault('no_extension',[]).append(entry.path)
    except PermissionError:
        print("访问权不够！")
    except Exception as e:
        print(f"访问出错！{e}")  
    return classify_file  
    
def main():
    path = input("请输入文件夹路径：")
    target = input("请输入目标文件夹：")
    classify = scan_and_classify(path)
    organize_files(target,classify)
    print("文件整理完成！")

if __name__ == "__main__":
    main()