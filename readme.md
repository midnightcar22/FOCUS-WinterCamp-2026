\# 🎯 YOLO目标检测项目



<div align="center">



!\[YOLO Logo](https://img.shields.io/badge/YOLO-v11-blue)

!\[Python](https://img.shields.io/badge/Python-3.9-green)

!\[PyTorch](https://img.shields.io/badge/PyTorch-2.5.1-red)

!\[License](https://img.shields.io/badge/License-MIT-yellow)

!\[Status](https://img.shields.io/badge/Status-完成-success)



\*\*一个基于YOLO11n的轻量级目标检测解决方案\*\*



\[项目概述](#-项目概述) • \[快速开始](#-快速开始) • \[模型性能](#-模型性能) • \[使用指南](#-使用指南) • \[项目结构](#-项目结构)



</div>



\## 📋 项目概述



本项目实现了基于 \*\*YOLO11n\*\* 的单类别目标检测模型，在有限的数据集上取得了优秀的检测性能。模型轻量高效，适合部署在资源受限的边缘设备上。



\### ✨ 核心特性

\- ✅ \*\*高性能\*\*: mAP@50 达到 99.5%

\- ✅ \*\*轻量化\*\*: 模型仅 5.5 MB

\- ✅ \*\*快速训练\*\*: 5.6 分钟完成训练

\- ✅ \*\*实时推理\*\*: 单帧推理时间 16.4 ms

\- ✅ \*\*易于部署\*\*: 支持 ONNX、TensorRT 等多种格式



\### 🎯 应用场景

\- 工业质检

\- 安防监控

\- 移动端物体检测

\- 实时视频分析



---



\## 🚀 快速开始



\### 环境要求

\- Python 3.8+

\- CUDA 11.8+ (GPU训练)

\- 至少 8GB GPU 显存



\### 安装步骤



1\. \*\*克隆仓库\*\*

```bash

git clone https://github.com/yourusername/yolo-detection-project.git

cd yolo-detection-project



2\.创建虚拟环境

python -m venv venv

source venv/bin/activate  # Linux/Mac

\# 或

venv\\Scripts\\activate     # Windows



3\.安装依赖

pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

pip install ultralytics

pip install -r requirements.txt



4\.检验安装

python -c "import torch; print(f'PyTorch版本: {torch.\_\_version\_\_}')"

python -c "from ultralytics import YOLO; print('Ultralytics 安装成功')"



训练曲线：

训练损失曲线 (平滑后):

├── box\_loss: 0.35 → 0.33

├── cls\_loss: 2.84 → 0.29

└── dfl\_loss: 0.89 → 0.86



数据结构

my\_dataset/

├── data.yaml           # 数据集配置文件

├── train/              # 训练集

│   ├── images/         # 训练图像

│   └── labels/         # YOLO格式标注文件

└── val/                # 验证集

&nbsp;   ├── images/         # 验证图像

&nbsp;   └── labels/         # 验证标注文件

