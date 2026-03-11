#!/bin/bash
# 验证测试 - 检查保存的文件内容

echo "=========================================="
echo "验证保存的项目文件"
echo "=========================================="

PROJECT_FILE="$HOME/.todo/Projects/Default Project"

if [ ! -f "$PROJECT_FILE" ]; then
    echo "错误: 项目文件不存在!"
    exit 1
fi

echo ""
echo "文件信息:"
ls -la "$PROJECT_FILE"

echo ""
echo "文件内容 (十六进制):"
xxd "$PROJECT_FILE"

echo ""
echo "分析文件内容:"
echo "----------------------------------------"

# 读取文件版本 (前8字节，大端序)
version=$(xxd -p -l 8 "$PROJECT_FILE" | head -1)
echo "文件版本 (原始): $version"

# 检查版本号
if [ "$version" = "0000000000000003" ]; then
    echo "[PASS] 文件版本正确: 3 (TASK_PRIORITY_VERSION)"
else
    echo "[WARN] 文件版本不是预期的 3"
fi

# 检查是否能读取到任务名称
echo ""
echo "检查任务数据:"
if strings "$PROJECT_FILE" | grep -q "Task 1"; then
    echo "[PASS] 找到 Task 1"
else
    echo "[FAIL] 未找到 Task 1"
fi

if strings "$PROJECT_FILE" | grep -q "Task 2"; then
    echo "[PASS] 找到 Task 2"
else
    echo "[FAIL] 未找到 Task 2"
fi

# 检查优先级信息是否保存
# 注意: 优先级作为整数存储，不会以字符串形式出现
# 但我们可以检查文件大小是否合理

file_size=$(stat -c%s "$PROJECT_FILE")
echo ""
echo "文件大小: $file_size 字节"

if [ $file_size -gt 100 ]; then
    echo "[PASS] 文件大小合理 (> 100 字节)"
else
    echo "[WARN] 文件大小较小，可能数据未完全保存"
fi

echo ""
echo "=========================================="
echo "验证完成"
echo "=========================================="
