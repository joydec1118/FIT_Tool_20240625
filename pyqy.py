from PyQt6.QtWidgets import QApplication, QMainWindow, QFileDialog, QVBoxLayout, QWidget
from PyQt6.QtCore import QUrl, QDir, QFileInfo
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWebEngineCore import QWebEngineProfile
import sys

class Browser(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt网页浏览器")
        self.setGeometry(100, 100, 1000, 600)
        
        # 创建中央小部件和布局
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        
        # 创建网页视图
        self.web_view = QWebEngineView()
        layout.addWidget(self.web_view)
        
        # 确保下载处理器被正确设置
        self.profile = QWebEngineProfile.defaultProfile()
        self.profile.downloadRequested.connect(self.handle_download)
        
        # 加载包含下载链接的网页
        self.web_view.load(QUrl("http://localhost:8501/"))
        
        print("浏览器已初始化，下载处理器已连接")
    
    def handle_download(self, download_item):
        # 在新版本的 PyQt5 中，API 有所变化
        # 使用 downloadFileName() 替代 suggestedFileName()
        try:
            # 尝试使用新的 API
            filename = download_item.downloadFileName()
            print(f"检测到下载请求: {filename}")
        except AttributeError:
            try:
                # 尝试使用旧的 API
                filename = download_item.suggestedFileName()
                print(f"检测到下载请求(旧 API): {filename}")
            except AttributeError:
                # 如果两种方法都失败，则使用默认文件名
                filename = "downloaded_file"
                print(f"无法获取文件名，使用默认名称: {filename}")
        
        # 弹出文件保存对话框让用户选择保存位置
        path, _ = QFileDialog.getSaveFileName(
            self, "保存文件", 
            QDir.homePath() + "/" + filename
        )
        
        print(f"选择的保存路径: {path}")
        
        if path:
            # 从完整路径中提取目录和文件名
            file_info = QFileInfo(path)
            directory = file_info.path()
            filename = file_info.fileName()
            
            # 设置下载目录和文件名
            download_item.setDownloadDirectory(directory)
            download_item.setDownloadFileName(filename)
            
            # 接受下载并开始
            download_item.accept()
            

        else:
            # 用户取消下载
            download_item.cancel()
            print("下载已取消")

# 确保应用程序实例在全局范围内可用
app = None

def main():
    global app
    app = QApplication([sys.argv])
    browser = Browser()
    browser.show()
    app.exec()

if __name__ == "__main__":
    main()