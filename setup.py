# AI工具导航站 - 快速启动脚本
# 使用方法：
#   1. 打开PowerShell
#   2. 进入项目目录：cd e:\PythonProject\ai_site
#   3. 运行此脚本：python setup.py

import os
import sys
import subprocess


def run_command(command, description):
    """运行命令并显示进度"""
    print(f"\n{'='*60}")
    print(f"📝 {description}")
    print(f"{'='*60}")
    result = subprocess.run(command, shell=True)
    if result.returncode != 0:
        print(f"❌ 错误：{description} 失败")
        return False
    print(f"✅ 完成：{description}")
    return True


def main():
    print("""
    ╔═══════════════════════════════════════════════════════╗
    ║       AI工具导航站 - 自动安装和初始化脚本            ║
    ╚═══════════════════════════════════════════════════════╝
    """)

    # 检查Python版本
    print(f"Python版本: {sys.version}")
    
    # 步骤1：安装依赖
    if not run_command("pip install Django Pillow", "安装Python依赖包"):
        return
    
    # 步骤2：创建数据库迁移文件
    if not run_command("python manage.py makemigrations", "创建数据库迁移文件"):
        return
    
    # 步骤3：执行数据库迁移
    if not run_command("python manage.py migrate", "执行数据库迁移"):
        return
    
    # 步骤4：创建演示数据
    print("\n" + "="*60)
    print("📊 创建演示数据（可选）")
    print("="*60)
    create_demo = input("是否创建演示数据？(y/n): ").lower()
    if create_demo == 'y':
        run_command("python manage.py create_demo_data", "创建演示数据")
    
    # 步骤5：创建超级用户
    print("\n" + "="*60)
    print("👤 创建管理员账户")
    print("="*60)
    create_admin = input("是否创建管理员账户？(y/n): ").lower()
    if create_admin == 'y':
        print("请按提示输入管理员信息：")
        run_command("python manage.py createsuperuser", "创建超级用户")
    
    # 完成
    print(f"""
    
    ╔═══════════════════════════════════════════════════════╗
    ║               🎉 安装完成！                           ║
    ╚═══════════════════════════════════════════════════════╝
    
    🚀 启动开发服务器：
       python manage.py runserver
    
    🌐 访问网站：
       前台: http://127.0.0.1:8000/
       后台: http://127.0.0.1:8000/admin/
    
    📖 更多信息请查看 README.md 文件
    """)


if __name__ == '__main__':
    main()
