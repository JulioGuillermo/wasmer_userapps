from django.contrib import admin

from simpleapp.models import DeployedApp, User


class DeployedAppAdmin(admin.ModelAdmin):
    """
    Custom Admin class for the DeployedApp model.

    This admin configuration ensures that:
    1. The 'owner' field is automatically set to the current user when a new app is created.
    2. Users can only modify DeployedApp instances they own.
    3. The 'owner' field is read-only for the owner to prevent accidental reassignment.
    4. For users who do not own an app, all fields become read-only.
    """

    readonly_fields = ("owner",)

    def save_model(self, request, obj, form, change):
        """
        Overrides the default save_model method to automatically assign the owner.

        For new DeployedApp instances (when 'change' is False), the 'owner'
        field is set to the user making the request.
        """
        if not change:
            obj.owner = request.user
        super().save_model(request, obj, form, change)

    def has_change_permission(self, request, obj=None):
        """
        Checks if the current user has permission to change a DeployedApp object.

        Users are allowed to change objects they own. If 'obj' is None, it means
        a new object is being added, which is also permitted.
        Uncomment the `or request.user.is_superuser` part to allow superusers
        to edit all objects.
        """
        return obj is None or obj.owner == request.user  # or request.user.is_superuser

    def get_readonly_fields(self, request, obj=None):
        """
        Determines which fields should be read-only based on user permissions and object state.

        If the user has change permission (i.e., they are the owner or adding a new app),
        only the 'owner' field is read-only.
        If the user does not have change permission for an existing object (i.e., they
        are not the owner), all fields are made read-only to prevent unauthorized edits.
        The return type is consistently a tuple of field names.
        """
        if self.has_change_permission(request, obj):
            return self.readonly_fields

        if obj:
            return (f.name for f in obj._meta.get_fields())

        return ()


admin.site.register(User)
admin.site.register(DeployedApp, DeployedAppAdmin)
