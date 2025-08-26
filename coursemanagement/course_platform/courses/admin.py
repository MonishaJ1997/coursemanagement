

# Register your models here.
from django.contrib import admin
from .models import Course, Teacher, Lesson


# Inline lessons inside Course
class LessonInline(admin.TabularInline):   # or StackedInline for bigger form
    model = Lesson
    extra = 1   # how many empty forms to display


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'description')
    inlines = [LessonInline]


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name',)
    filter_horizontal = ('courses',)  # Better UI for ManyToMany


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'course')
    list_filter = ('course',)
