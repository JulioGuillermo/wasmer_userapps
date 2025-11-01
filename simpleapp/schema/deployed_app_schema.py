import graphene
from graphene_django.types import DjangoObjectType

from simpleapp.models import DeployedApp


class DeployedAppType(DjangoObjectType):
    """
    GraphQL type for the DeployedApp model.
    """

    class Meta:
        model = DeployedApp
        fields = ("id", "owner", "active")


class DeployedAppQuery(graphene.ObjectType):
    """
    GraphQL queries for DeployedApp objects.
    """

    all_apps = graphene.List(DeployedAppType)
    get_app = graphene.Field(DeployedAppType, id=graphene.String())

    def resolve_all_apps(self, info, **kwargs):
        """
        Resolves the all_apps query, returning all DeployedApp instances.
        """
        return DeployedApp.objects.all()

    def resolve_get_app(self, info, id):
        """
        Resolves the get_app query, returning a single DeployedApp instance by ID.
        Returns None if no app with the given ID is found.
        """
        try:
            return DeployedApp.objects.get(id=id)
        except DeployedApp.DoesNotExist:
            return None


class ToggleDeployedApp(graphene.Mutation):
    """
    GraphQL mutation to toggle the 'active' status of a DeployedApp.
    """

    deployed_app = graphene.Field(DeployedAppType)
    success = graphene.Boolean(description="Indicates if the operation was successful.")
    message = graphene.String(
        description="A message providing details about the operation's outcome."
    )

    class Arguments:
        """
        Input arguments for the ToggleDeployedApp mutation.
        """

        id = graphene.String(
            required=True, description="The ID of the DeployedApp to toggle."
        )

    @classmethod
    def mutate(cls, root, info, id):
        """
        Executes the mutation to toggle the 'active' status of a DeployedApp.

        Args:
            root: The root object.
            info: The resolve info.
            id (str): The ID of the DeployedApp to be toggled.

        Returns:
            ToggleDeployedApp: An instance of ToggleDeployedApp with the updated app,
                              success status, and a descriptive message.
        """
        try:
            deployed_app = DeployedApp.objects.get(id=id)
        except DeployedApp.DoesNotExist:
            return ToggleDeployedApp(
                success=False,
                message=f"DeployedApp with ID {id} not found.",
            )

        deployed_app.active = not deployed_app.active
        deployed_app.save()
        return ToggleDeployedApp(
            deployed_app=deployed_app,
            success=True,
            message=f"DeployedApp ({deployed_app.id}) -> {deployed_app.active}",
        )


class DeployedAppMutation(graphene.ObjectType):
    """
    GraphQL mutations for DeployedApp objects.
    """

    toggle_app = ToggleDeployedApp.Field()
