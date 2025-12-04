from django.contrib import admin
from django.core.exceptions import PermissionDenied
from .models import Project, Profile, Contact


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'updated_at')
    search_fields = ('user__username', 'introduction')
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(user=request.user)
    
    def has_change_permission(self, request, obj=None):
        if obj is not None:
            if not request.user.is_superuser and obj.user != request.user:
                return False
        return super().has_change_permission(request, obj)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'created_at', 'live_url')
    list_filter = ('user', 'created_at')
    search_fields = ('title', 'subtitle', 'description')
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(user=request.user)
    
    def save_model(self, request, obj, form, change):
        if not change:  # If creating a new object
            obj.user = request.user
        else:  # If editing an existing object
            # Prevent non-superusers from editing other users' projects
            if not request.user.is_superuser and obj.user != request.user:
                raise PermissionDenied("You can only edit your own projects.")
        super().save_model(request, obj, form, change)
    
    def has_change_permission(self, request, obj=None):
        if obj is not None:
            # Non-superusers can only edit their own projects
            if not request.user.is_superuser and obj.user != request.user:
                return False
        return super().has_change_permission(request, obj)
    
    def has_delete_permission(self, request, obj=None):
        if obj is not None:
            # Non-superusers can only delete their own projects
            if not request.user.is_superuser and obj.user != request.user:
                return False
        return super().has_delete_permission(request, obj)


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('created_at',)
    date_hierarchy = 'created_at'
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        # Regular users can see all contacts (or you can restrict this)
        return qs
