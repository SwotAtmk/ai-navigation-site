from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Category, Tag, AITool


def index(request):
    """首页"""
    categories = Category.objects.all()
    featured_tools = AITool.objects.filter(is_featured=True)[:6]
    
    context = {
        'categories': categories,
        'featured_tools': featured_tools,
    }
    return render(request, 'index.html', context)


def category_detail(request, slug):
    """分类详情页"""
    category = get_object_or_404(Category, slug=slug)
    tools = AITool.objects.filter(category=category)
    
    context = {
        'category': category,
        'tools': tools,
    }
    return render(request, 'category_detail.html', context)


def tool_detail(request, slug):
    """工具详情页"""
    tool = get_object_or_404(AITool, slug=slug)
    tool.increment_views()
    
    # 获取相关工具（同分类）
    related_tools = AITool.objects.filter(category=tool.category).exclude(id=tool.id)[:4]
    
    context = {
        'tool': tool,
        'related_tools': related_tools,
    }
    return render(request, 'tool_detail.html', context)


def search(request):
    """搜索页面"""
    query = request.GET.get('q', '')
    tools = AITool.objects.none()
    
    if query:
        tools = AITool.objects.filter(
            Q(name__icontains=query) | 
            Q(description__icontains=query)
        ).distinct()
    
    context = {
        'query': query,
        'tools': tools,
        'count': tools.count(),
    }
    return render(request, 'search.html', context)


def tag_detail(request, slug):
    """标签详情页"""
    tag = get_object_or_404(Tag, slug=slug)
    tools = tag.tools.all()
    
    context = {
        'tag': tag,
        'tools': tools,
    }
    return render(request, 'tag_detail.html', context)
