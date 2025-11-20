from django.core.management.base import BaseCommand
from navigator.models import Category, Tag, AITool


class Command(BaseCommand):
    help = '创建演示数据'

    def handle(self, *args, **options):
        self.stdout.write('开始创建演示数据...')

        # 创建分类
        categories_data = [
            {'name': 'AI写作', 'description': '文本生成、写作助手、内容创作工具', 'icon': 'fas fa-pen-fancy', 'order': 1},
            {'name': 'AI绘画', 'description': '图像生成、图片编辑、艺术创作工具', 'icon': 'fas fa-paint-brush', 'order': 2},
            {'name': 'AI编程', 'description': '代码生成、编程助手、开发工具', 'icon': 'fas fa-code', 'order': 3},
            {'name': 'AI视频', 'description': '视频生成、视频编辑、动画制作工具', 'icon': 'fas fa-video', 'order': 4},
            {'name': 'AI音频', 'description': '语音生成、音乐创作、音频处理工具', 'icon': 'fas fa-music', 'order': 5},
            {'name': 'AI对话', 'description': '聊天机器人、对话AI、问答助手', 'icon': 'fas fa-comments', 'order': 6},
        ]

        categories = {}
        for cat_data in categories_data:
            cat, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults=cat_data
            )
            categories[cat_data['name']] = cat
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ 创建分类: {cat.name}'))

        # 创建标签
        tags_data = [
            {'name': '免费', 'color': '#10b981'},
            {'name': '付费', 'color': '#f59e0b'},
            {'name': '开源', 'color': '#3b82f6'},
            {'name': '中文支持', 'color': '#ec4899'},
            {'name': 'API', 'color': '#8b5cf6'},
            {'name': '桌面应用', 'color': '#06b6d4'},
        ]

        tags = {}
        for tag_data in tags_data:
            tag, created = Tag.objects.get_or_create(
                name=tag_data['name'],
                defaults=tag_data
            )
            tags[tag_data['name']] = tag
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ 创建标签: {tag.name}'))

        # 创建AI工具
        tools_data = [
            {
                'name': 'ChatGPT',
                'description': 'OpenAI开发的大型语言模型，支持自然对话、文本生成、代码编写等多种任务。',
                'url': 'https://chat.openai.com/',
                'category': 'AI对话',
                'tags': ['付费', 'API'],
                'is_featured': True,
            },
            {
                'name': 'Midjourney',
                'description': '强大的AI图像生成工具，通过文字描述创造精美的艺术作品和插画。',
                'url': 'https://www.midjourney.com/',
                'category': 'AI绘画',
                'tags': ['付费'],
                'is_featured': True,
            },
            {
                'name': 'GitHub Copilot',
                'description': 'AI编程助手，实时提供代码建议和自动补全，提升开发效率。',
                'url': 'https://github.com/features/copilot',
                'category': 'AI编程',
                'tags': ['付费', 'API'],
                'is_featured': True,
            },
            {
                'name': 'Stable Diffusion',
                'description': '开源的AI图像生成模型，可在本地运行，提供灵活的图像创作能力。',
                'url': 'https://stability.ai/',
                'category': 'AI绘画',
                'tags': ['开源', '免费'],
                'is_featured': True,
            },
            {
                'name': 'Notion AI',
                'description': '集成在Notion中的AI写作助手，帮助你快速创建和优化文档内容。',
                'url': 'https://www.notion.so/product/ai',
                'category': 'AI写作',
                'tags': ['付费'],
                'is_featured': True,
            },
            {
                'name': 'Runway',
                'description': 'AI视频生成和编辑平台，提供视频特效、绿幕、慢动作等多种功能。',
                'url': 'https://runwayml.com/',
                'category': 'AI视频',
                'tags': ['付费'],
                'is_featured': True,
            },
            {
                'name': 'Jasper',
                'description': 'AI内容创作平台，专注于营销文案、博客文章、社交媒体内容生成。',
                'url': 'https://www.jasper.ai/',
                'category': 'AI写作',
                'tags': ['付费', 'API'],
                'is_featured': False,
            },
            {
                'name': 'ElevenLabs',
                'description': 'AI语音生成工具，提供逼真的文字转语音服务，支持多种语言和声音。',
                'url': 'https://elevenlabs.io/',
                'category': 'AI音频',
                'tags': ['付费', 'API'],
                'is_featured': False,
            },
            {
                'name': 'Claude',
                'description': 'Anthropic开发的AI助手，擅长长文本理解和生成，注重安全性。',
                'url': 'https://claude.ai/',
                'category': 'AI对话',
                'tags': ['免费', 'API', '中文支持'],
                'is_featured': False,
            },
            {
                'name': 'Cursor',
                'description': 'AI驱动的代码编辑器，内置GPT-4，提供智能代码补全和重构建议。',
                'url': 'https://cursor.sh/',
                'category': 'AI编程',
                'tags': ['免费', '桌面应用'],
                'is_featured': False,
            },
        ]

        for tool_data in tools_data:
            category_name = tool_data.pop('category')
            tag_names = tool_data.pop('tags')
            
            tool, created = AITool.objects.get_or_create(
                name=tool_data['name'],
                defaults={
                    **tool_data,
                    'category': categories[category_name],
                }
            )
            
            # 添加标签
            for tag_name in tag_names:
                tool.tags.add(tags[tag_name])
            
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ 创建工具: {tool.name}'))

        self.stdout.write(self.style.SUCCESS('\n✨ 演示数据创建完成！'))
        self.stdout.write(f'共创建：')
        self.stdout.write(f'  - {Category.objects.count()} 个分类')
        self.stdout.write(f'  - {Tag.objects.count()} 个标签')
        self.stdout.write(f'  - {AITool.objects.count()} 个AI工具')
