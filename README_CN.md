# 1688 爬虫 MVP

一个为 OpenClaw 设计的技能，用于在 1688.com 上搜索产品并下载图片/详情。基于 MVP 原则构建，旨在实现快速且直接的执行。

## 特色功能

- **直接搜索**：输入关键词，爬虫即可找到热门产品。
- **图片下载器**：自动将产品图片下载到本地机器。
- **详情提取**：保存产品描述和链接。
- **Playwright 驱动**：使用高级浏览器自动化技术导航 1688。

## 安装步骤

1. 克隆仓库：
   ```bash
   git clone https://github.com/USER/1688.git
   cd 1688
   ```
2. 安装依赖：
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```

## 使用方法 (OpenClaw)

在 OpenClaw 中安装后，您可以通过以下指令触发：
> “去 1688 搜索猫咪玩具，下载前 10 个商品图片和详情，保存到桌面”

## 开源协议

MIT
