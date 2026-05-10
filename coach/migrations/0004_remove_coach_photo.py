from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('coach', '0003_alter_coach_photo'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='coach',
            name='photo',
        ),
    ]