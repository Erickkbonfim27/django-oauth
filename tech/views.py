from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from allauth.socialaccount.models import SocialAccount

def index(request):
    return render(request, 'index.html')

@login_required
def members(request):
    social = SocialAccount.objects.get(user=request.user, provider='github')
    github_data = social.extra_data

    context = {
        'user': {
            'name': github_data.get('name') or github_data.get('login'),
            'avatar_url': github_data.get('avatar_url'),
            'followers': github_data.get('followers'),
            'following': github_data.get('following'),
        }
    }

    return render(request, 'members.html', context)
