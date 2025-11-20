from django.contrib import admin
from .models import Category, Tag, AITool


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'order', 'created_at']
    list_editable = ['order']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['order', 'name']


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'color', 'created_at']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['color']


@admin.register(AITool)
class AIToolAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'is_featured', 'views', 'created_at']
    list_filter = ['category', 'tags', 'is_featured', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    filter_horizontal = ['tags']
    list_editable = ['is_featured']
    readonly_fields = ['views', 'created_at', 'updated_at']
    
    fieldsets = (
        ('基本信息', {
            'fields': ('name', 'slug', 'description', 'url', 'logo')
        }),
        ('分类和标签', {
            'fields': ('category', 'tags')
        }),
        ('设置', {
            'fields': ('is_featured',)
        }),
        ('统计信息', {
            'fields': ('views', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['make_featured', 'remove_featured']
    
    @admin.action(description='设为推荐')
    def make_featured(self, request, queryset):
        updated = queryset.update(is_featured=True)
        self.message_user(request, f'成功将 {updated} 个工具设为推荐')
    
    @admin.action(description='取消推荐')
    def remove_featured(self, request, queryset):
        updated = queryset.update(is_featured=False)
        self.message_user(request, f'成功取消 {updated} 个工具的推荐状态')


# 自定义后台站点标题
admin.site.site_header = 'AI工具导航站管理后台'
admin.site.site_title = 'AI导航管理'
admin.site.index_title = '欢迎使用AI工具导航站管理系统'
