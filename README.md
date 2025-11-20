# AI工具导航站

一个功能完整的AI工具导航网站，使用Django开发，支持后台管理、分类浏览、站内搜索、标签筛选等功能。

## ✨ 功能特性

- 🎨 **现代化UI设计** - 暗色主题、玻璃态效果、渐变色、平滑动画
- 📱 **响应式布局** - 完美适配移动端、平板和桌面设备
- 🔍 **站内搜索** - 支持按名称和描述搜索AI工具
- 📂 **分类管理** - 多级分类系统，灵活组织工具
- 🏷️ **标签系统** - 支持多标签筛选
- ⭐ **推荐功能** - 首页展示精选工具
- 📊 **浏览统计** - 自动记录工具访问次数
- 🛠️ **强大后台** - Django Admin自定义管理界面

## 🚀 快速开始

### 环境要求

- Python 3.8+
- pip

### 安装步骤

1. **克隆项目（或进入项目目录）**
```bash
cd e:\PythonProject\ai_site
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **数据库迁移**
```bash
python manage.py makemigrations
python manage.py migrate
```

4. **创建超级用户**
```bash
python manage.py createsuperuser
```
按提示输入用户名、邮箱和密码。

5. **启动开发服务器**
```bash
python manage.py runserver
```

6. **访问网站**
- 前台：http://127.0.0.1:8000/
- 后台：http://127.0.0.1:8000/admin/

## 📖 使用说明

### 后台管理

1. 访问 http://127.0.0.1:8000/admin/ 并使用超级用户登录
2. 添加分类：点击"分类"-"添加分类"
3. 添加标签：点击"标签"-"添加标签"
4. 添加AI工具：点击"AI工具"-"添加AI工具"
   - 填写工具名称、描述、URL
   - 选择所属分类
   - 添加相关标签
   - 勾选"推荐"可在首页展示

### 前台功能

- **首页**：查看推荐工具和所有分类
- **分类浏览**：点击分类卡片查看该分类下的所有工具
- **搜索**：在导航栏或Hero区域搜索框输入关键词
- **工具详情**：点击工具卡片查看详细信息和访问链接
- **标签筛选**：点击标签查看具有相同标签的工具

## 📁 项目结构

```
ai_site/
├── ai_site/              # 项目配置目录
│   ├── __init__.py
│   ├── settings.py       # 项目设置
│   ├── urls.py          # 主路由配置
│   ├── wsgi.py
│   └── asgi.py
├── navigator/           # 导航应用
│   ├── models.py        # 数据模型
│   ├── views.py         # 视图函数
│   ├── urls.py          # 应用路由
│   └── admin.py         # 后台管理配置
├── templates/           # HTML模板
│   ├── base.html        # 基础模板
│   ├── index.html       # 首页
│   ├── category_detail.html
│   ├── tool_detail.html
│   ├── tag_detail.html
│   └── search.html
├── static/              # 静态文件
│   ├── css/
│   │   └── style.css    # 主样式文件
│   └── js/
│       └── main.js      # 前端脚本
├── media/               # 上传文件（自动创建）
├── manage.py            # Django管理脚本
├── requirements.txt     # 依赖列表
└── README.md            # 项目说明
```

## 🎨 技术栈

- **后端框架**：Django 5.x
- **数据库**：SQLite（可升级至PostgreSQL/MySQL）
- **前端**：HTML5 + CSS3 + JavaScript
- **图标**：Font Awesome 6.4
- **字体**：Inter

## 🔧 开发建议

### 添加更多功能

1. **用户系统**：添加用户注册、登录、收藏功能
2. **评论系统**：允许用户评论和评分
3. **全文搜索**：集成Elasticsearch提升搜索体验
4. **API接口**：使用Django REST framework提供API
5. **缓存优化**：使用Redis缓存热门数据

### 部署到生产环境

1. 修改 `settings.py`：
   - 设置 `DEBUG = False`
   - 配置 `ALLOWED_HOSTS`
   - 使用环境变量管理 `SECRET_KEY`
   - 配置生产数据库（PostgreSQL/MySQL）

2. 收集静态文件：
```bash
python manage.py collectstatic
```

3. 使用 Gunicorn + Nginx 部署

## 📝 许可证

MIT License

## 🤝 贡献

欢迎提交Issue和Pull Request！

---

**开发者**: AI工具导航站团队  
**版本**: 1.0.0  
**最后更新**: 2025-11-20
