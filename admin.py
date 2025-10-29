from django.contrib import admin
from django.utils.html import format_html
from django.utils import timezone
from books.models import Book, BookIssue  # ✅ FIXED import

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'available_copies', 'total_copies')
    list_editable = ('available_copies', 'total_copies')
    search_fields = ('title', 'author')


@admin.register(BookIssue)
class BookIssueAdmin(admin.ModelAdmin):
    list_display = ('book', 'student', 'return_status')
    search_fields = ('book__title', 'student__username')
    actions = ['mark_as_returned', 'mark_as_pending']

    def return_status(self, obj):
        if obj.return_date and obj.return_date < timezone.now():
            return format_html('<span style="color:red;">❌ Pending</span>')
        else:
            return format_html('<span style="color:green;">✅ Returned</span>')
    return_status.short_description = 'Return Status'

    def mark_as_returned(self, request, queryset):
        for issue in queryset:
            issue.return_date = timezone.now()
            issue.save()
        self.message_user(request, "Selected books marked as Returned ✅")
    mark_as_returned.short_description = "Mark selected as Returned ✅"

    def mark_as_pending(self, request, queryset):
        for issue in queryset:
            issue.return_date = timezone.now() - timezone.timedelta(days=5)
            issue.save()
        self.message_user(request, "Selected books marked as Pending ❌")
    mark_as_pending.short_description = "Mark selected as Pending ❌"
