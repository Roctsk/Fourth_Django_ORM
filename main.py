import django_setup
from django.contrib.auth.models import User
from tasks.models import Task

# Створення користувача
user = User.objects.create_user(username='valerasss12', password='12a45')


task = Task.objects.create(
    title='Завдання з ORMas',
    description='Зробити таску без адмінкиas',
    status='postponed',
    assigned_to=user
)

new_user = User.objects.create_user("neww_user", password="12345")
task.assigned_to = new_user
task.save()


print(task)
print(task.assigned_to.username)