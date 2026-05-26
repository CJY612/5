#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图片处理使用示例
"""

from image_processor import ImageProcessor
from PIL import Image
import os


def example_basic_usage():
    """基本使用示例"""
    print("示例 1: 基本使用")
    print("-" * 50)
    
    # 创建测试图片
    if not os.path.exists("sample.png"):
        img = Image.new('RGB', (400, 300), color=(100, 150, 200))
        img.save("sample.png")
    
    # 创建处理器
    processor = ImageProcessor("sample.png")
    processor.display_info()
    
    # 调整大小并保存
    processor.resize(300, 225).save("sample_resized.png")
    print()


def example_chain_operations():
    """链式操作示例"""
    print("示例 2: 链式操作")
    print("-" * 50)
    
    # 创建测试图片
    if not os.path.exists("sample.png"):
        img = Image.new('RGB', (400, 300), color=(100, 150, 200))
        img.save("sample.png")
    
    processor = ImageProcessor("sample.png")
    
    # 链式调用多个操作
    processor.resize(200, 150) \
             .rotate(30) \
             .adjust_brightness(1.1) \
             .adjust_saturation(1.2) \
             .save("sample_processed.png")
    print()


def example_grayscale_conversion():
    """灰度转换示例"""
    print("示例 3: 灰度转换")
    print("-" * 50)
    
    # 创建测试图片
    if not os.path.exists("sample.png"):
        img = Image.new('RGB', (400, 300), color=(100, 150, 200))
        img.save("sample.png")
    
    processor = ImageProcessor("sample.png")
    processor.to_grayscale().save("sample_gray.png")
    print()


def example_crop():
    """裁剪示例"""
    print("示例 4: 裁剪")
    print("-" * 50)
    
    # 创建测试图片
    if not os.path.exists("sample.png"):
        img = Image.new('RGB', (400, 300), color=(100, 150, 200))
        img.save("sample.png")
    
    processor = ImageProcessor("sample.png")
    # 裁剪中心 200x150 区域
    processor.crop(100, 75, 300, 225).save("sample_cropped.png")
    print()


def example_flip():
    """翻转示例"""
    print("示例 5: 翻转")
    print("-" * 50)
    
    # 创建测试图片
    if not os.path.exists("sample.png"):
        img = Image.new('RGB', (400, 300), color=(100, 150, 200))
        img.save("sample.png")
    
    processor = ImageProcessor("sample.png")
    processor.flip_horizontal().save("sample_flipped_h.png")
    
    processor.reset().flip_vertical().save("sample_flipped_v.png")
    print()


if __name__ == "__main__":
    print("\n" + "=" * 50)
    print("图片处理工具使用示例")
    print("=" * 50 + "\n")
    
    example_basic_usage()
    example_chain_operations()
    example_grayscale_conversion()
    example_crop()
    example_flip()
    
    print("=" * 50)
    print("所有示例执行完毕!")
    print("=" * 50)
