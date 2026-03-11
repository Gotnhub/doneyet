#!/bin/bash
cd /home/jizhenyi/WorksJ/WorkTmpsJ/wt260311J/T2J/K25/doneyet

# 清理之前的测试项目
rm -f ~/.todo/Projects/TestPriority ~/.todo/Projects/q ~/.todo/Projects/Default\ Project 2>/dev/null

echo "=========================================="
echo "开始测试任务优先级功能"
echo "=========================================="

chmod +x test_doneyet.exp
expect ./test_doneyet.exp 2>&1

echo ""
echo "5. 验证保存的文件是否存在"
echo "----------------------------------------"
sleep 0.5

found_file=""
for proj in "TestPriority" "q" "Default Project"; do
    if [ -f "$HOME/.todo/Projects/$proj" ]; then
        found_file="$proj"
        break
    fi
done

if [ -n "$found_file" ]; then
    echo "   项目文件存在: ~/.todo/Projects/$found_file"
    ls -la "$HOME/.todo/Projects/$found_file"
else
    echo "   错误: 项目文件不存在!"
    echo "   目录内容:"
    ls -la ~/.todo/Projects/
fi

echo ""
echo "=========================================="
echo "测试完成!"
echo "=========================================="
