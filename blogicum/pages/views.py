from django.shortcuts import render

def about(request):
    """Страница 'О проекте'."""
    context = {
        'title': 'О проекте',
        'description': 'Блогикум — это платформа для публикации личных дневников.',
    }
    return render(request, 'pages/about.html', context)


def rules(request):
    """Страница с правилами."""
    context = {
        'title': 'Наши правила',
        'rules': [
            'Будьте вежливы и уважайте других пользователей',
            'Не публикуйте спам или рекламу',
            'Соблюдайте авторские права',
            'Запрещены оскорбления и дискриминация',
            'Администрация оставляет за собой право модерировать контент',
        ]
    }
    return render(request, 'pages/rules.html', context)