#!/usr/bin/env python3
"""
测试任务优先级功能的脚本
由于 doneyet 是一个 ncurses 应用程序，我们使用 expect 来模拟用户交互
"""

import pexpect
import os
import time
import sys

def test_priority_feature():
    """测试优先级功能的完整流程"""

    # 清理之前的测试项目
    project_dir = os.path.expanduser("~/.todo/Projects/")
    test_project_name = "TestPriority"

    # 确保目录存在
    os.makedirs(project_dir, exist_ok=True)

    # 清理之前的测试项目和意外创建的 "q" 项目
    for proj in [test_project_name, "q"]:
        if os.path.exists(project_dir + proj):
            os.remove(project_dir + proj)
            print(f"已清理之前的项目: {project_dir}{proj}")

    print("=" * 60)
    print("开始测试任务优先级功能")
    print("=" * 60)

    # 启动程序
    child = pexpect.spawn("./doneyet", timeout=5)

    # 等待程序启动
    time.sleep(0.5)

    # 读取初始输出以了解当前状态
    try:
        initial_output = child.read_nonblocking(2000, timeout=0.5)
        initial_str = initial_output.decode('utf-8', errors='ignore')
        print(f"\n初始屏幕内容:\n{initial_str[:500]}")
    except:
        initial_str = ""
        print("\n无法读取初始屏幕内容")

    # 检查是否有现有项目列表
    # 如果没有项目，程序会等待输入项目名称
    # 如果有项目，程序会显示项目列表

    print("\n创建新项目...")
    # 尝试发送项目名称
    child.sendline(test_project_name)
    time.sleep(0.5)

    print("\n1. 创建第一个任务，设为 High 优先级")
    print("-" * 40)

    # 按 'a' 创建任务
    child.send('a')
    time.sleep(0.3)

    # 输入任务名称
    child.sendline("Task 1 - High Priority")
    time.sleep(0.3)

    # 选择 High 优先级（在列表中 High 是第3个选项）
    # 默认选中 Low(0)，需要按两次下箭头到 High(2)
    child.send('\x1b[B')  # 下箭头 - 到 Medium
    time.sleep(0.1)
    child.send('\x1b[B')  # 下箭头 - 到 High
    time.sleep(0.1)
    child.send('\r')  # 回车确认
    time.sleep(0.3)

    print("   已创建任务1并设置为 High 优先级")

    print("\n2. 创建第二个任务，设为 Low 优先级")
    print("-" * 40)

    # 按 'a' 创建第二个任务
    child.send('a')
    time.sleep(0.3)

    # 输入任务名称
    child.sendline("Task 2 - Low Priority")
    time.sleep(0.3)

    # 选择 Low 优先级（默认就是 Low，直接回车）
    child.send('\r')  # 回车确认
    time.sleep(0.3)

    print("   已创建任务2并设置为 Low 优先级")

    print("\n3. 编辑任务2，将优先级从 Low 改为 Medium")
    print("-" * 40)

    # 选择第二个任务（按 'j' 向下移动）
    child.send('j')
    time.sleep(0.2)

    # 按 'p' 编辑优先级
    child.send('p')
    time.sleep(0.3)

    # 选择 Medium（按一次下箭头）
    child.send('\x1b[B')  # 下箭头 - 到 Medium
    time.sleep(0.1)
    child.send('\r')  # 回车确认
    time.sleep(0.3)

    print("   已将任务2的优先级改为 Medium")

    print("\n4. 保存并退出")
    print("-" * 40)

    # 按 'S' 保存
    child.send('S')
    time.sleep(0.5)

    # 按 'q' 退出
    child.send('q')
    time.sleep(0.5)

    print("   已保存并退出")

    # 等待程序结束
    child.close()

    print("\n5. 验证保存的文件是否存在")
    print("-" * 40)

    # 等待文件写入
    time.sleep(0.5)

    # 检查是否创建了正确的项目文件或错误的 "q" 文件
    found_project = None
    for proj in [test_project_name, "q"]:
        if os.path.exists(project_dir + proj):
            found_project = proj
            break

    if found_project:
        print(f"   项目文件存在: {project_dir}{found_project}")
        file_size = os.path.getsize(project_dir + found_project)
        print(f"   文件大小: {file_size} 字节")
        if found_project != test_project_name:
            print(f"   警告: 项目名称为 '{found_project}' 而不是 '{test_project_name}'")
            test_project_name = found_project
    else:
        print("   错误: 项目文件不存在!")
        # 列出目录内容帮助调试
        if os.path.exists(project_dir):
            print(f"   目录 {project_dir} 内容:")
            for f in os.listdir(project_dir):
                print(f"      - {f}")
        return False

    print("\n6. 重新打开程序，检查优先级是否保留")
    print("-" * 40)

    # 重新启动程序
    child2 = pexpect.spawn("./doneyet", timeout=5)
    time.sleep(0.5)

    # 选择刚才创建的项目（通常是第一个）
    child2.send('\r')  # 选择第一个项目
    time.sleep(0.5)

    # 截取屏幕内容来验证
    try:
        # 尝试读取屏幕内容
        screen = child2.read_nonblocking(4000, timeout=1)
        screen_str = screen.decode('utf-8', errors='ignore')

        print("   屏幕内容预览:")
        print("   " + "-" * 40)
        lines = screen_str.split('\n')
        for line in lines[:20]:
            if line.strip():
                print(f"   {line}")
        print("   " + "-" * 40)

        # 检查是否包含优先级信息
        has_high = 'High' in screen_str
        has_medium = 'Medium' in screen_str

        print("\n   验证结果:")
        if has_high:
            print("   [PASS] 找到 High 优先级任务")
        else:
            print("   [FAIL] 未找到 High 优先级任务")

        if has_medium:
            print("   [PASS] 找到 Medium 优先级任务")
        else:
            print("   [FAIL] 未找到 Medium 优先级任务")

        # 检查是否包含任务名称
        has_task1 = 'Task 1' in screen_str
        has_task2 = 'Task 2' in screen_str

        if has_task1:
            print("   [PASS] 找到 Task 1")
        else:
            print("   [FAIL] 未找到 Task 1")

        if has_task2:
            print("   [PASS] 找到 Task 2")
        else:
            print("   [FAIL] 未找到 Task 2")

        success = has_high and has_medium and has_task1 and has_task2

    except Exception as e:
        print(f"   读取屏幕内容时出错: {e}")
        success = False

    # 退出程序
    child2.send('q')
    time.sleep(0.3)
    child2.close()

    print("\n" + "=" * 60)
    if success:
        print("所有测试通过!")
    else:
        print("测试失败!")
    print("=" * 60)

    return success

if __name__ == "__main__":
    try:
        success = test_priority_feature()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n测试过程中出现错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
