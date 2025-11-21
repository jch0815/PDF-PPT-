import sys
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, 
                            QPushButton, QLabel, QFileDialog, QWidget, QMessageBox,
                            QProgressBar)
from PyQt5.QtCore import Qt
from pdf2image import convert_from_path
from pptx import Presentation
from pptx.util import Inches
import tempfile

class PDFtoPPTConverter(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PDF转PPT工具")
        self.setGeometry(100, 100, 500, 300)
        
        # 初始化变量
        self.pdf_path = ""
        self.output_path = ""
        self.temp_dir = tempfile.mkdtemp()
        
        # 创建主部件和布局
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        layout = QVBoxLayout()
        main_widget.setLayout(layout)
        
        # PDF选择部分
        pdf_layout = QHBoxLayout()
        self.pdf_label = QLabel("未选择PDF文件")
        self.pdf_label.setWordWrap(True)
        pdf_button = QPushButton("选择PDF文件")
        pdf_button.clicked.connect(self.select_pdf)
        pdf_layout.addWidget(self.pdf_label, stretch=4)
        pdf_layout.addWidget(pdf_button, stretch=1)
        
        # 输出选择部分
        output_layout = QHBoxLayout()
        self.output_label = QLabel("未设置输出位置")
        self.output_label.setWordWrap(True)
        output_button = QPushButton("设置输出位置")
        output_button.clicked.connect(self.set_output)
        output_layout.addWidget(self.output_label, stretch=4)
        output_layout.addWidget(output_button, stretch=1)
        
        # 转换按钮
        convert_button = QPushButton("开始转换")
        convert_button.clicked.connect(self.convert_pdf_to_ppt)
        
        # 进度条
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        
        # 添加到主布局
        layout.addLayout(pdf_layout)
        layout.addLayout(output_layout)
        layout.addWidget(convert_button)
        layout.addWidget(self.progress_bar)
        
    def select_pdf(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "选择PDF文件", "", "PDF文件 (*.pdf)"
        )
        if file_path:
            self.pdf_path = file_path
            self.pdf_label.setText(f"已选择: {file_path}")
    
    def set_output(self):
        default_name = os.path.splitext(os.path.basename(self.pdf_path))[0] + ".pptx" if self.pdf_path else "output.pptx"
        file_path, _ = QFileDialog.getSaveFileName(
            self, "设置输出PPT文件", default_name, "PPT文件 (*.pptx)"
        )
        if file_path:
            if not file_path.endswith('.pptx'):
                file_path += '.pptx'
            self.output_path = file_path
            self.output_label.setText(f"将保存到: {file_path}")
    
    def convert_pdf_to_ppt(self):
        if not self.pdf_path:
            QMessageBox.warning(self, "警告", "请先选择PDF文件!")
            return
        if not self.output_path:
            QMessageBox.warning(self, "警告", "请先设置输出位置!")
            return
        
        try:
            self.progress_bar.setVisible(True)
            self.progress_bar.setValue(0)
            QApplication.processEvents()  # 更新UI
            
            # 将PDF转换为图像
            images = convert_from_path(self.pdf_path)
            total_pages = len(images)
            
            # 创建PPTX
            prs = Presentation()
            prs.slide_width = Inches(10)
            prs.slide_height = Inches(7.5)
            
            for i, image in enumerate(images):
                # 更新进度
                progress = int((i + 1) / total_pages * 100)
                self.progress_bar.setValue(progress)
                QApplication.processEvents()  # 更新UI
                
                # 保存临时图像
                temp_img_path = os.path.join(self.temp_dir, f"page_{i}.png")
                image.save(temp_img_path, 'PNG')
                
                # 添加到PPT
                slide = prs.slides.add_slide(prs.slide_layouts[6])  # 空白幻灯片
                left = top = Inches(0)
                slide.shapes.add_picture(temp_img_path, left, top, width=prs.slide_width, height=prs.slide_height)
            
            # 保存PPTX
            prs.save(self.output_path)
            
            self.progress_bar.setValue(100)
            QMessageBox.information(self, "完成", f"转换完成! 文件已保存到:\n{self.output_path}")
            
        except Exception as e:
            QMessageBox.critical(self, "错误", f"转换过程中发生错误:\n{str(e)}")
        finally:
            self.progress_bar.setVisible(False)
            
            # 清理临时文件
            for file in os.listdir(self.temp_dir):
                os.remove(os.path.join(self.temp_dir, file))
            os.rmdir(self.temp_dir)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    converter = PDFtoPPTConverter()
    converter.show()
    sys.exit(app.exec_())