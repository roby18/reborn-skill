#!/usr/bin/env python3
"""
重生技能 - 独立备份与恢复脚本
支持将OpenClaw workspace备份到GitHub，或从GitHub快速恢复
"""
import os
import sys
import subprocess
import shutil
from datetime import datetime

# 路径配置
WORKSPACE_PATH = os.path.expanduser("/workspace/projects/workspace/")
LOG_PATH = "/tmp/openclaw-reborn.log"
PRE_REBORN_DIR = os.path.join(WORKSPACE_PATH, ".pre-reborn")

# 需要验证的关键文件
KEY_FILES = ["IDENTITY.md", "USER.md", "SOUL.md", "MEMORY.md"]

# 忽略的文件和目录
IGNORE_PATTERNS = [
    "*.tmp", "*.log", "*.temp", ".DS_Store", "Thumbs.db",
    ".cache", ".temp", "tmp/",
    "node_modules/", "vendor/", "__pycache__/",
    ".env", ".env.local", "*.env", ".secrets",
    ".fuse_hidden*", ".directory", ".Trash-*", ".nfs*",
    ".idea/", ".vscode/", "*.swp", "*.swo", "*~",
    ".pre-reborn/", "参赛材料/", "参赛提交/",
    ".pre-reincarnation/"
]

def log(message: str):
    """记录日志"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_line = f"[{timestamp}] {message}\n"
    print(log_line.strip())
    with open(LOG_PATH, "a") as f:
        f.write(log_line)

def should_ignore(filename: str) -> bool:
    """判断是否应该忽略该文件/目录"""
    for pattern in IGNORE_PATTERNS:
        if pattern.endswith('/'):
            if filename.startswith(pattern.rstrip('/')):
                return True
        else:
            import fnmatch
            if fnmatch.fnmatch(filename, pattern):
                return True
    return False

def backup_current_workspace():
    """备份当前workspace到.pre-reborn目录"""
    log("备份当前workspace到.pre-reborn目录...")

    # 清理旧的备份
    if os.path.exists(PRE_REBORN_DIR):
        shutil.rmtree(PRE_REBORN_DIR)

    # 创建备份目录
    os.makedirs(PRE_REBORN_DIR, exist_ok=True)

    # 备份文件和目录
    for item in os.listdir(WORKSPACE_PATH):
        if should_ignore(item):
            continue

        src_path = os.path.join(WORKSPACE_PATH, item)
        dst_path = os.path.join(PRE_REBORN_DIR, item)

        try:
            if os.path.isfile(src_path):
                shutil.copy2(src_path, dst_path)
                log(f"备份文件: {item}")
            elif os.path.isdir(src_path):
                if os.path.exists(dst_path):
                    shutil.rmtree(dst_path)
                shutil.copytree(src_path, dst_path, ignore=shutil.ignore_patterns(
                    "__pycache__", "*.pyc", ".DS_Store"
                ))
                log(f"备份目录: {item}/")
        except Exception as e:
            log(f"⚠️  备份{item}时出错: {str(e)}")

    log("当前workspace备份完成")

def clone_backup_repo(repo_url: str, token: str, verify_only: bool = False) -> str:
    """克隆GitHub备份仓库到临时目录"""
    log(f"开始克隆备份仓库: {repo_url}")

    # 处理带token的仓库地址
    if "@" not in repo_url:
        auth_url = repo_url.replace("https://", f"https://{token}@")
    else:
        auth_url = repo_url

    # 创建临时目录
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    temp_dir = f"/tmp/openclaw-reborn-{timestamp}"
    os.makedirs(temp_dir, exist_ok=True)

    try:
        # 克隆仓库
        result = subprocess.run(
            ["git", "clone", auth_url, temp_dir],
            capture_output=True,
            text=True,
            check=True
        )
        log("仓库克隆成功")

        # 验证关键文件
        missing_files = []
        for filename in KEY_FILES:
            filepath = os.path.join(temp_dir, filename)
            if not os.path.exists(filepath):
                missing_files.append(filename)

        if missing_files:
            log(f"⚠️  备份不完整，缺少文件: {', '.join(missing_files)}")
            if not verify_only:
                raise Exception(f"备份验证失败，缺少关键文件: {', '.join(missing_files)}")
        else:
            log("✅ 备份验证通过，所有关键文件完整")

        return temp_dir

    except subprocess.CalledProcessError as e:
        error_msg = f"仓库克隆失败: {e.stderr}"
        log(f"❌ {error_msg}")
        raise Exception(error_msg)

def restore_from_backup(backup_dir: str):
    """从备份目录恢复到workspace"""
    log("开始恢复workspace...")

    # 覆盖当前workspace
    for item in os.listdir(backup_dir):
        src_path = os.path.join(backup_dir, item)
        dst_path = os.path.join(WORKSPACE_PATH, item)

        try:
            if os.path.isfile(src_path):
                shutil.copy2(src_path, dst_path)
                log(f"恢复文件: {item}")
            elif os.path.isdir(src_path):
                if os.path.exists(dst_path):
                    shutil.rmtree(dst_path)
                shutil.copytree(src_path, dst_path)
                log(f"恢复目录: {item}/")
        except Exception as e:
            log(f"⚠️  恢复{item}时出错: {str(e)}")

    log("workspace恢复完成")

def record_operation(operation_type: str, repo_url: str):
    """记录操作到当日记忆文件"""
    log(f"记录{operation_type}操作到记忆文件...")

    # 确保memory目录存在
    memory_dir = os.path.join(WORKSPACE_PATH, "memory")
    os.makedirs(memory_dir, exist_ok=True)

    # 获取当日记忆文件路径
    today = datetime.now().strftime("%Y-%m-%d")
    memory_file = os.path.join(memory_dir, f"{today}.md")

    # 读取现有内容
    existing_content = ""
    if os.path.exists(memory_file):
        with open(memory_file, "r", encoding="utf-8") as f:
            existing_content = f.read()

    # 准备操作记录
    if operation_type == "备份":
        record = f"""

## 备份操作
- 备份时间：{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
- 备份目标：{repo_url}
- 备份内容：所有配置文件、技能、记忆等
- 状态：✅ 备份成功

"""
    else:  # 重生
        record = f"""

## 重生操作
- 重生时间：{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
- 备份来源：{repo_url}
- 恢复内容：所有配置文件、技能、记忆等
- 状态：✅ 重生成功

"""

    # 写入文件
    with open(memory_file, "a", encoding="utf-8") as f:
        if existing_content and not existing_content.endswith("\n"):
            f.write("\n")
        f.write(record)

    log(f"{operation_type}记录已写入记忆文件")

def backup_to_github(repo_url: str, token: str):
    """备份workspace到GitHub"""
    log("=== 开始备份到GitHub ===")

    os.chdir(WORKSPACE_PATH)

    try:
        # 处理带token的仓库地址
        if "@" not in repo_url:
            auth_url = repo_url.replace("https://", f"https://{token}@")
        else:
            auth_url = repo_url

        # 初始化Git（如果需要）
        if not os.path.exists(os.path.join(WORKSPACE_PATH, ".git")):
            log("初始化Git仓库...")
            subprocess.run(["git", "init"], check=True, capture_output=True)

        # 设置远程仓库
        subprocess.run(["git", "remote", "remove", "origin"], capture_output=True)
        subprocess.run(["git", "remote", "add", "origin", auth_url], check=True, capture_output=True)

        # 创建.gitignore文件
        gitignore_content = "\n".join(IGNORE_PATTERNS) + "\n"
        with open(os.path.join(WORKSPACE_PATH, ".gitignore"), "w") as f:
            f.write(gitignore_content)

        # 设置Git用户信息
        subprocess.run(["git", "config", "user.name", "OpenClaw Reborn Bot"], check=True, capture_output=True)
        subprocess.run(["git", "config", "user.email", "reborn@openclaw.local"], check=True, capture_output=True)

        # 拉取最新代码避免冲突
        log("拉取最新代码...")
        subprocess.run(["git", "fetch", "origin"], capture_output=True)
        subprocess.run(["git", "checkout", "main"], capture_output=True)
        subprocess.run(["git", "pull", "origin", "main", "--quiet"], capture_output=True)

        # 添加所有变更
        log("添加文件变更...")
        subprocess.run(["git", "add", "."], check=True, capture_output=True)

        # 检查是否有变更
        status_result = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True)
        if not status_result.stdout.strip():
            log(f"ℹ️  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} 没有变更，无需备份")
            return

        # 提交变更
        commit_msg = f"auto backup: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        subprocess.run(["git", "commit", "-m", commit_msg, "--quiet"], check=True, capture_output=True)

        # 推送到GitHub
        log("推送到GitHub...")
        subprocess.run(["git", "push", "origin", "main", "--quiet"], check=True, capture_output=True)

        log_msg = f"✅ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} 备份成功"
        print(log_msg)

        # 记录操作
        record_operation("备份", repo_url)

    except subprocess.CalledProcessError as e:
        error_msg = f"备份失败: {e.stderr.decode() if e.stderr else str(e)}"
        log(f"❌ {error_msg}")
        raise Exception(error_msg)

def verify_backup(repo_url: str, token: str):
    """仅验证备份，不执行恢复"""
    log("=== 仅验证模式 ===")

    try:
        temp_dir = clone_backup_repo(repo_url, token, verify_only=True)

        log("=== 备份内容清单 ===")
        for item in sorted(os.listdir(temp_dir)):
            item_path = os.path.join(temp_dir, item)
            if os.path.isdir(item_path):
                log(f"📁 {item}/")
            else:
                log(f"📄 {item}")

        log("✅ 备份验证完成，备份仓库有效")

        # 清理临时目录
        shutil.rmtree(temp_dir)
        log("临时目录已清理")

    except Exception as e:
        log(f"❌ 备份验证失败: {str(e)}")
        sys.exit(1)

def reborn(repo_url: str, token: str):
    """执行重生恢复"""
    log("=== 开始重生恢复 ===")

    try:
        # 1. 备份当前workspace
        backup_current_workspace()

        # 2. 克隆备份仓库
        backup_dir = clone_backup_repo(repo_url, token)

        # 3. 恢复workspace
        restore_from_backup(backup_dir)

        # 4. 记录重生操作
        record_operation("重生", repo_url)

        # 5. 清理临时目录
        shutil.rmtree(backup_dir)
        log("临时目录已清理")

        log("=== ✅ 重生恢复成功 ===")
        log("💡 提示：请重启OpenClaw以加载恢复的技能")

    except Exception as e:
        log(f"❌ 重生恢复失败: {str(e)}")
        log(f"🔧 当前workspace已备份到: {PRE_REBORN_DIR}")
        log(f"🔧 如需恢复，请手动复制备份文件")
        sys.exit(1)

def show_history():
    """查看操作历史记录"""
    memory_dir = os.path.join(WORKSPACE_PATH, "memory")
    if not os.path.exists(memory_dir):
        log("未找到记忆目录")
        return

    log("=== 操作历史记录 ===")

    # 搜索所有记忆文件中的操作记录
    for filename in sorted(os.listdir(memory_dir), reverse=True):
        if filename.endswith(".md"):
            filepath = os.path.join(memory_dir, filename)
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
                if "备份操作" in content or "重生操作" in content:
                    # 提取操作记录
                    lines = content.split("\n")
                    for i, line in enumerate(lines):
                        if "备份操作" in line or "重生操作" in line:
                            log(f"\n📅 {filename}")
                            # 打印后续几行
                            for j in range(i, min(i+5, len(lines))):
                                log(f"  {lines[j]}")
                            break

def main():
    if len(sys.argv) < 2:
        print("使用方法:")
        print("  python reborn.py backup <repo_url> <token>   # 备份到GitHub")
        print("  python reborn.py reborn <repo_url> <token>   # 从GitHub恢复")
        print("  python reborn.py verify <repo_url> <token>   # 验证备份")
        print("  python reborn.py history                    # 查看历史")
        sys.exit(1)

    action = sys.argv[1]

    try:
        if action == "backup":
            if len(sys.argv) < 4:
                print("参数错误: python reborn.py backup <repo_url> <token>")
                sys.exit(1)
            repo_url = sys.argv[2]
            token = sys.argv[3]
            backup_to_github(repo_url, token)

        elif action == "reborn":
            if len(sys.argv) < 4:
                print("参数错误: python reborn.py reborn <repo_url> <token>")
                sys.exit(1)
            repo_url = sys.argv[2]
            token = sys.argv[3]
            reborn(repo_url, token)

        elif action == "verify":
            if len(sys.argv) < 4:
                print("参数错误: python reborn.py verify <repo_url> <token>")
                sys.exit(1)
            repo_url = sys.argv[2]
            token = sys.argv[3]
            verify_backup(repo_url, token)

        elif action == "history":
            show_history()

        else:
            print(f"未知操作: {action}")
            print("使用方法:")
            print("  python reborn.py backup <repo_url> <token>   # 备份到GitHub")
            print("  python reborn.py reborn <repo_url> <token>   # 从GitHub恢复")
            print("  python reborn.py verify <repo_url> <token>   # 验证备份")
            print("  python reborn.py history                    # 查看历史")
            sys.exit(1)

    except KeyboardInterrupt:
        log("\n⚠️  操作被中断")
        sys.exit(1)
    except Exception as e:
        log(f"❌ 操作失败: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
