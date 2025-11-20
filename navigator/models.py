from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    """AI工具分类"""
    name = models.CharField('分类名称', max_length=100)
    slug = models.SlugField('URL别名', max_length=100, unique=True, blank=True)
    description = models.TextField('描述', blank=True)
    icon = models.CharField('图标', max_length=50, blank=True, help_text='Font Awesome图标名称，例如：fa-robot')
    order = models.IntegerField('排序', default=0, help_text='数字越小越靠前')
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '分类'
        verbose_name_plural = '分类'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name, allow_unicode=True)
        super().save(*args, **kwargs)


class Tag(models.Model):
    """AI工具标签"""
    name = models.CharField('标签名称', max_length=50)
    slug = models.SlugField('URL别名', max_length=50, unique=True, blank=True)
    color = models.CharField('颜色', max_length=20, default='#3b82f6', help_text='十六进制颜色代码')
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        verbose_name = '标签'
        verbose_name_plural = '标签'
        ordering = ['name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name, allow_unicode=True)
        super().save(*args, **kwargs)


class AITool(models.Model):
    """AI工具"""
    name = models.CharField('工具名称', max_length=200)
    slug = models.SlugField('URL别名', max_length=200, unique=True, blank=True)
    description = models.TextField('描述')
    url = models.URLField('网站链接')
    logo = models.ImageField('Logo', upload_to='logos/', blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='tools', verbose_name='分类')
    tags = models.ManyToManyField(Tag, related_name='tools', verbose_name='标签', blank=True)
    is_featured = models.BooleanField('推荐', default=False, help_text='是否在首页展示')
    views = models.IntegerField('浏览次数', default=0)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = 'AI工具'
        verbose_name_plural = 'AI工具'
        ordering = ['-is_featured', '-created_at']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name, allow_unicode=True)
        super().save(*args, **kwargs)

    def increment_views(self):
        """增加浏览次数"""
        self.views += 1
        self.save(update_fields=['views'])
