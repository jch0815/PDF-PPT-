# PDF转PPT图形化程序

一个简单易用的图形界面工具，用于将PDF文档转换为PowerPoint演示文稿。

## 功能特点

- 直观的图形用户界面，操作简单
- 支持选择任意PDF文件进行转换
- 自定义输出PPT文件的位置和名称
- 实时显示转换进度
- 自动清理临时文件，节省存储空间

## 系统要求

- Windows系统
- Python 3.6或更高版本

## 安装依赖

在运行程序之前，请确保安装以下Python库：

```bash
pip install PyQt5
pip install pdf2image
pip install python-pptx
```

注意：`pdf2image`需要额外的依赖：
- Windows系统需要安装[poppler for Windows](https://github.com/oschwartz10612/poppler-windows/releases/)
- 下载后解压并将bin目录添加到系统环境变量PATH中

## 使用方法

1. 运行`PDF转PPT图形化程序.py`
2. 点击"选择PDF文件"按钮，选择要转换的PDF文档
3. 点击"设置输出位置"按钮，选择PPT文件的保存位置
4. 点击"开始转换"按钮，等待转换完成
5. 转换完成后，程序会显示成功消息，并指示PPT文件的保存位置

## 技术实现

- 使用PyQt5构建图形用户界面
- 利用pdf2image库将PDF页面转换为图像
- 使用python-pptx库创建PowerPoint演示文稿
- 通过临时文件处理转换过程中的图像数据

## 注意事项

- 转换大文件可能需要较长时间，请耐心等待
- 确保有足够的磁盘空间存储临时文件和最终输出的PPT文件
- 转换质量取决于原始PDF文件的分辨率和内容复杂度

## 许可证

本项目采用MIT许可证。
