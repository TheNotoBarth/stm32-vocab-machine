# STM32 单词机
这是一个经过清理与归档的STM32词汇学习机项目，具体完成日期为`2024-08-26`
[早期演示视频](https://www.bilibili.com/video/BV1wYs7erEWg)

## 仓库目录结构
- `firmware/stm32cube/`：STM32 固件工程（STM32CubeMX 标准结构）
  - 包含`Core/`、`Drivers/`、链接脚本、启动文件、`WM.ioc`配置文件、`Makefile`编译文件
- `tools/data-prep/`：用于词汇和汉字预处理的Python脚本
- `data/raw/`：原始词汇表、高频词汇表、中文翻译文本
- `docs/`：项目说明文档
- `archive/notes/`：仅作参考留存的旧草稿笔记

## 数据与闪存说明
原始闪存页映射说明文档保留在：
- `docs/data-layout-notes.txt`