
# import cv2
# import numpy as np
# import os
# from glob import glob

# # 左右肺掩膜路径
# left_dir = r'F:\WorkPlace\Python\Lung_segmentation\NLM-MontgomeryCXRSet\MontgomerySet\ManualMask\leftMask'
# right_dir = r'F:\WorkPlace\Python\Lung_segmentation\NLM-MontgomeryCXRSet\MontgomerySet\ManualMask\rightMask'
# save_dir = r'F:\WorkPlace\Python\Lung_segmentation\data\Mask'

# # 创建保存目录
# os.makedirs(save_dir, exist_ok=True)

# # 获取左肺文件列表
# left_files = sorted(glob(os.path.join(left_dir, '*.png')))

# print(f"共检测到 {len(left_files)} 个左肺掩膜文件。")

# for left_path in left_files:
#     name = os.path.basename(left_path)
#     right_path = os.path.join(right_dir, name)
#     save_path = os.path.join(save_dir, name)

#     # 检查右肺掩膜是否存在
#     if not os.path.exists(right_path):
#         print(f"缺少右肺掩膜：{right_path}")
#         continue

#     # 读取灰度掩膜
#     left_mask = cv2.imread(left_path, cv2.IMREAD_GRAYSCALE)
#     right_mask = cv2.imread(right_path, cv2.IMREAD_GRAYSCALE)

#     # 二值化(确保非0区域为255)
#     left_mask = (left_mask > 127).astype(np.uint8) * 255
#     right_mask = (right_mask > 127).astype(np.uint8) * 255

#     # 合并左右肺掩膜
#     combined = np.maximum(left_mask, right_mask)

#     # 保存合并结果
#     cv2.imwrite(save_path, combined)

# print("掩膜合并完成！输出目录：", save_dir)

import cv2

# 读取图像
image = cv2.imread(r'F:\WorkPlace\Python\Lung_segmentation\data\CXR_png\MCUCXR_0001_0.png')

# 获取图像的形状（高度、宽度和通道数）
height, width, channels = image.shape

print(f"Image Shape: Height={height}, Width={width}, Channels={channels}")

from PIL import Image

# 打开图像
image = Image.open(r'F:\WorkPlace\Python\Lung_segmentation\data\Mask\MCUCXR_0001_0.png')

# 获取图像的通道数
channels = image.getbands()

print("Image Channels:", channels)
