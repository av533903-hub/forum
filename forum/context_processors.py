from post.models import Post  # Adjust import based on your Post model location

def sidebar_posts(request):
    """
    Context processor to add latest posts to all templates
    """
    latest_posts = Post.objects.all().order_by('-pub_date')[:20]  # Get last 20 posts
    return {
        'sidebar_latest_posts': latest_posts,
    }