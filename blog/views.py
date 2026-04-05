from django.shortcuts import render

posts = [
    {
        'author': 'CoreyMS',
        'title': 'blog post',
        'content': 'First post',
        'date_posted': 'August 30, 2024'
    },
    {
        'author': 'JaneDoe',
        'title': 'Mastering Python in 30 Days',
        'content': 'They say it takes 10,000 hours to master a skill. I say it takes 30 days and a lot of coffee.',
        'date_posted': 'January 15, 2025'
    },
    {
        'author': 'DevDan',
        'title': 'Why CSS Grid is Awesome',
        'content': 'Let’s look at why CSS Grid makes complex layouts an absolute breeze compared to older methods.',
        'date_posted': 'March 12, 2025'
    },
    {
        'author': 'TechTinker',
        'title': 'My First AI Project',
        'content': 'I built a model that can predict if a picture is a blueberry muffin or a chihuahua. Spoiler: it still gets confused.',
        'date_posted': 'June 05, 2025'
    }
]

def home(request):
    context = {
        'posts': posts
    }
    return render(request, 'blog/home.html', context)

def about(request):
    return render(request, 'blog/about.html')
