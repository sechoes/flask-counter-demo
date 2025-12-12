from flask import Flask
import os
import socket
from datetime import datetime

app = Flask(__name__)

# 计数器文件路径
COUNTER_FILE = "/data/counter.txt"


def get_counter():
    """获取当前计数器值"""
    try:
        with open(COUNTER_FILE, "r") as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        return 0


def increment_counter():
    """增加计数器"""
    count = get_counter() + 1
    with open(COUNTER_FILE, "w") as f:
        f.write(str(count))
    return count


@app.route("/")
def hello():
    # 增加访问计数
    visits = increment_counter()

    # 获取主机名
    hostname = socket.gethostname()

    # 当前时间
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 生成HTML响应
    html = """
    <html>
        <head>
            <title>Flask Counter Demo</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 40px; }
                .container { max-width: 800px; margin: 0 auto; }
                .info { background: #f0f0f0; padding: 20px; border-radius: 10px; }
                h1 { color: #333; }
                .count { font-size: 24px; color: #e74c3c; font-weight: bold; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>🚀 Flask Counter Application</h1>
                <div class="info">
                    <h2>📊 访问统计</h2>
                    <p>这是第 <span class="count">#{visits}</span> 次访问</p>

                    <h2>🖥️ 服务器信息</h2>
                    <p><b>主机名:</b> {hostname}</p>
                    <p><b>当前时间:</b> {current_time}</p>

                    <h2>🔧 环境信息</h2>
                    <p><b>Python版本:</b> {python_version}</p>
                    <p><b>运行环境:</b> Docker Container</p>
                </div>
                <p style="margin-top: 30px; color: #666;">
                    每次刷新页面，计数器都会增加 1！
                </p>
            </div>
        </body>
    </html>
    """

    return html.format(
        visits=visits,
        hostname=hostname,
        current_time=current_time,
        python_version=os.getenv("PYTHON_VERSION", "3.9")
    )


if __name__ == "__main__":
    # 确保数据目录存在
    os.makedirs(os.path.dirname(COUNTER_FILE), exist_ok=True)

    # 启动应用
    app.run(host='0.0.0.0', port=5000, debug=True)