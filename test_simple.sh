#!/bin/bash
# 简单的测试脚本 - 使用 expect 进行自动化测试

cd /home/jizhenyi/WorksJ/WorkTmpsJ/wt260311J/T2J/K25/doneyet

# 清理之前的测试项目
rm -f ~/.todo/Projects/TestPriority ~/.todo/Projects/q 2>/dev/null

echo "=========================================="
echo "开始测试任务优先级功能"
echo "=========================================="

# 创建 expect 脚本
cat > /tmp/test_doneyet.exp << 'EOF'
#!/usr/bin/expect -f

set timeout 5

# 启动程序
spawn ./doneyet

# 等待程序启动
sleep 0.5

# 创建新项目
send -- "TestPriority\r"
sleep 0.5

# 1. 创建第一个任务，设为 High 优先级
send -- "a"
sleep 0.3
send -- "Task 1 - High Priority\r"
sleep 0.3
# 选择 High (按两次下箭头)
send -- "\033[B"
sleep 0.1
send -- "\033[B"
sleep 0.1
send -- "\r"
sleep 0.3

# 2. 创建第二个任务，设为 Low 优先级
send -- "a"
sleep 0.3
send -- "Task 2 - Low Priority\r"
sleep 0.3
# 选择 Low (默认，直接回车)
send -- "\r"
sleep 0.3

# 3. 编辑任务2，将优先级从 Low 改为 Medium
# 选择第二个任务
send -- "j"
sleep 0.2
# 按 p 编辑优先级
send -- "p"
sleep 0.3
# 选择 Medium (按一次下箭头)
send -- "\033[B"
sleep 0.1
send -- "\r"
sleep 0.3

# 4. 保存并退出
send -- "S"
sleep 0.5
send -- "q"
sleep 0.5

expect eof
EOF

chmod +x /tmp/test_doneyet.exp
expect /tmp/test_doneyet.exp

echo ""
echo "5. 验证保存的文件是否存在"
echo "----------------------------------------"
sleep 0.5

if [ -f ~/.todo/Projects/TestPriority ]; then
    echo "   项目文件存在: ~/.todo/Projects/TestPriority"
    ls -la ~/.todo/Projects/TestPriority
elif [ -f ~/.todo/Projects/q ]; then
    echo "   警告: 项目文件名是 'q' 而不是 'TestPriority'"
    ls -la ~/.todo/Projects/q
else
    echo "   错误: 项目文件不存在!"
    echo "   目录内容:"
    ls -la ~/.todo/Projects/
fi

echo ""
echo "6. 重新打开程序，检查优先级是否保留"
echo "----------------------------------------"

# 创建第二个 expect 脚本来验证
cat > /tmp/verify_doneyet.exp << 'EOF'
#!/usr/bin/expect -f

set timeout 5

# 启动程序
spawn ./doneyet

# 等待程序启动
sleep 0.5

# 选择第一个项目
send -- "\r"
sleep 0.5

# 截取屏幕内容
# 由于 expect 难以读取 ncurses 屏幕内容，我们直接退出
send -- "q"
sleep 0.3

expect eof
EOF

chmod +x /tmp/verify_doneyet.exp
expect /tmp/verify_doneyet.exp

# 检查文件内容（十六进制查看）
echo ""
echo "检查保存的文件内容（十六进制）:"
echo "----------------------------------------"
if [ -f ~/.todo/Projects/TestPriority ]; then
    xxd ~/.todo/Projects/TestPriority | head -20
elif [ -f ~/.todo/Projects/q ]; then
    xxd ~/.todo/Projects/q | head -20
fi

echo ""
echo "=========================================="
echo "测试完成!"
echo "=========================================="
