from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(
            name='KnowledgeSource',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=240)),
                ('author', models.CharField(blank=True, max_length=180)),
                ('source_type', models.CharField(choices=[('quran', 'Qur’an'), ('hadith', 'Hadith'), ('book', 'Book / Commentary'), ('fatwa', 'Fatwa'), ('research', 'Academic research'), ('other', 'Other')], default='book', max_length=20)),
                ('language', models.CharField(default='Arabic', max_length=40)),
                ('publisher', models.CharField(blank=True, max_length=180)),
                ('edition', models.CharField(blank=True, max_length=120)),
                ('publication_year', models.PositiveSmallIntegerField(blank=True, null=True)),
                ('rights_basis', models.CharField(blank=True, help_text='e.g. public domain, permission, licensed access', max_length=240)),
                ('description', models.TextField(blank=True)),
                ('file', models.FileField(blank=True, null=True, upload_to='knowledge_sources/')),
                ('external_url', models.URLField(blank=True)),
                ('review_status', models.CharField(choices=[('unreviewed', 'Unreviewed'), ('in_review', 'In review'), ('verified', 'Verified'), ('rejected', 'Rejected')], default='unreviewed', max_length=20)),
                ('is_public', models.BooleanField(default=False)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('owner', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='knowledge_sources', to=settings.AUTH_USER_MODEL)),
            ],
            options={'ordering': ['-created_at']},
        ),
    ]
