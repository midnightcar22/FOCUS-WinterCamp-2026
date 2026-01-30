"""
YOLO 数据集配置文件验证脚本 (verify_data.py)
作用：快速检查 data.yaml 及数据路径是否正确，避免直接训练时出错。
"""

import os
from ultralytics import YOLO

def main():
    # ========== 【请确认此路径】 ==========
    your_data_yaml_path = r'C:\Users\ch\my_dataset\data.yaml'
    # =====================================

    print("=" * 50)
    print("开始验证 data.yaml 配置文件...")
    print(f"检查文件: {your_data_yaml_path}")
    print("=" * 50)

    # 1. 检查文件是否存在
    if not os.path.exists(your_data_yaml_path):
        print(f"❌ 错误：找不到配置文件！")
        print(f"   请检查路径是否正确: {your_data_yaml_path}")
        return

    # 2. 尝试加载模型并验证数据
    try:
        print("正在加载模型进行验证...")
        model = YOLO('yolov8n.pt')
        # 核心：使用 epochs=0 来触发数据加载检查
        model.train(data=your_data_yaml_path, epochs=0, imgsz=640)

        print("=" * 50)
        print("✅ 验证成功！")
        print("✅ data.yaml 配置文件正确。")
        print("✅ 数据集路径和标签文件加载成功。")
        print("=" * 50)
        print("提示：可以开始正式训练 (运行 train.py)。")

    except Exception as e:
        print(f"❌ 验证过程中发生错误:")
        print(f"   错误详情: {e}")

if __name__ == '__main__':
    main()