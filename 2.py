#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单图片处理工具
支持图片缩放、旋转、灰度转换等基本操作
"""

from PIL import Image, ImageEnhance
import os
from pathlib import Path


class ImageProcessor:
    """图片处理类"""
    
    def __init__(self, image_path):
        """
        初始化图片处理器
        
        Args:
            image_path: 图片文件路径
        """
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"图片文件不存在: {image_path}")
        
        self.image_path = image_path
        self.image = Image.open(image_path)
        self.original_image = self.image.copy()
    
    def resize(self, width, height):
        """
        调整图片大小
        
        Args:
            width: 目标宽度
            height: 目标高度
        
        Returns:
            self: 支持链式调用
        """
        self.image = self.image.resize((width, height), Image.Resampling.LANCZOS)
        print(f"✓ 图片已调整大小为: {width}x{height}")
        return self
    
    def rotate(self, angle):
        """
        旋转图片
        
        Args:
            angle: 旋转角度（度数），顺时针为正
        
        Returns:
            self: 支持链式调用
        """
        self.image = self.image.rotate(angle, expand=True)
        print(f"✓ 图片已旋转: {angle}度")
        return self
    
    def to_grayscale(self):
        """
        转换为灰度图
        
        Returns:
            self: 支持链式调用
        """
        self.image = self.image.convert('L')
        print("✓ 已转换为灰度图")
        return self
    
    def adjust_brightness(self, factor):
        """
        调整亮度
        
        Args:
            factor: 亮度系数 (0.5为暗, 1.0为原亮度, 2.0为亮)
        
        Returns:
            self: 支持链式调用
        """
        enhancer = ImageEnhance.Brightness(self.image)
        self.image = enhancer.enhance(factor)
        print(f"✓ 亮度已调整: {factor}倍")
        return self
    
    def adjust_contrast(self, factor):
        """
        调整对比度
        
        Args:
            factor: 对比度系数 (0.5为低对比, 1.0为原对比, 2.0为高对比)
        
        Returns:
            self: 支持链式调用
        """
        enhancer = ImageEnhance.Contrast(self.image)
        self.image = enhancer.enhance(factor)
        print(f"✓ 对比度已调整: {factor}倍")
        return self
    
    def adjust_saturation(self, factor):
        """
        调整饱和度
        
        Args:
            factor: 饱和度系数 (0.0为灰度, 1.0为原饱和度, 2.0为高饱和)
        
        Returns:
            self: 支持链式调用
        """
        enhancer = ImageEnhance.Color(self.image)
        self.image = enhancer.enhance(factor)
        print(f"✓ 饱和度已调整: {factor}倍")
        return self
    
    def flip_horizontal(self):
        """
        水平翻转图片
        
        Returns:
            self: 支持链式调用
        """
        self.image = self.image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        print("✓ 图片已水平翻转")
        return self
    
    def flip_vertical(self):
        """
        垂直翻转图片
        
        Returns:
            self: 支持链式调用
        """
        self.image = self.image.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
        print("✓ 图片已垂直翻转")
        return self
    
    def crop(self, left, top, right, bottom):
        """
        裁剪图片
        
        Args:
            left: 左边界
            top: 顶部边界
            right: 右边界
            bottom: 底部边界
        
        Returns:
            self: 支持链式调用
        """
        self.image = self.image.crop((left, top, right, bottom))
        print(f"✓ 图片已裁剪: ({left}, {top}, {right}, {bottom})")
        return self
    
    def save(self, output_path):
        """
        保存处理后的图片
        
        Args:
            output_path: 输出文件路径
        """
        # 创建输出目录（如果不存在）
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        self.image.save(output_path, quality=95)
        print(f"✓ 图片已保存: {output_path}")
    
    def get_info(self):
        """
        获取图片信息
        
        Returns:
            dict: 包含图片信息的字典
        """
        info = {
            '文件名': os.path.basename(self.image_path),
            '尺寸': self.image.size,
            '宽度': self.image.width,
            '高度': self.image.height,
            '格式': self.image.format,
            '模式': self.image.mode,
        }
        return info
    
    def display_info(self):
        """显示图片信息"""
        info = self.get_info()
        print("\n=== 图片信息 ===")
        for key, value in info.items():
            print(f"{key}: {value}")
        print("================\n")
    
    def reset(self):
        """重置为原始图片"""
        self.image = self.original_image.copy()
        print("✓ 已重置为原始图片")
        return self


def main():
    """主函数 - 演示图片处理"""
    print("=== 简单图片处理演示 ===\n")
    
    # 创建测试图片
    test_image_path = "test_image.png"
    
    # 如果没有测试图片，创建一个
    if not os.path.exists(test_image_path):
        print("创建测试图片...")
        img = Image.new('RGB', (200, 200), color='red')
        # 添加一些颜色区域
        pixels = img.load()
        for i in range(100, 200):
            for j in range(100, 200):
                pixels[i, j] = (0, 255, 0)  # 绿色
        img.save(test_image_path)
        print(f"✓ 测试图片已创建: {test_image_path}\n")
    
    try:
        # 创建处理器实例
        processor = ImageProcessor(test_image_path)
        
        # 显示原始信息
        processor.display_info()
        
        # 处理1: 调整大小和灰度转换
        processor.resize(150, 150).to_grayscale().save("output_grayscale.png")
        processor.reset()
        
        # 处理2: 调整亮度和对比度
        processor.adjust_brightness(1.2).adjust_contrast(1.3).save("output_bright.png")
        processor.reset()
        
        # 处理3: 旋转并翻转
        processor.rotate(45).flip_horizontal().save("output_rotated.png")
        processor.reset()
        
        # 处理4: 裁剪
        processor.crop(0, 0, 100, 100).save("output_cropped.png")
        processor.reset()
        
        print("\n=== 处理完成 ===")
        print("已生成以下输出文件:")
        print("  - output_grayscale.png (灰度)")
        print("  - output_bright.png (亮度/对比度调整)")
        print("  - output_rotated.png (旋转/翻转)")
        print("  - output_cropped.png (裁剪)")
        
    except Exception as e:
        print(f"错误: {e}")


if __name__ == "__main__":
    main()
