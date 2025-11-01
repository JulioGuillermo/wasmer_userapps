import graphene
from graphene_django.types import DjangoObjectType

from simpleapp.models import User
from simpleapp.models.user_model import UserPlan


class UserType(DjangoObjectType):
    """
    Defines the GraphQL type for the User model.
    Maps Django User model fields to GraphQL fields.
    """

    class Meta:
        model = User
        fields = (
            "id",
            "username",
            "plan",
        )


class UserQuery(graphene.ObjectType):
    """
    Defines the GraphQL queries related to the User model.
    Provides methods to retrieve all users or a single user by ID.
    """

    all_users = graphene.List(UserType)
    get_user = graphene.Field(UserType, id=graphene.String())

    def resolve_all_users(self, info, **kwargs):
        """
        Resolves the 'all_users' query.
        Returns a list of all User objects in the database.
        """
        return User.objects.all()

    def resolve_get_user(self, info, id):
        """
        Resolves the 'get_user' query.
        Retrieves a single User object by its ID.

        Args:
            info: The GraphQL execution context.
            id (str): The unique identifier of the user to retrieve.

        Returns:
            UserType: The User object if found, otherwise None.
        """
        try:
            return User.objects.get(id=id)
        except User.DoesNotExist:
            return None


class UpgradeAccount(graphene.Mutation):
    """
    GraphQL mutation to upgrade a user's account plan.

    This mutation allows changing a user's plan to 'PRO'.
    It returns the updated user, a success status, and a message indicating the outcome.
    """

    user = graphene.Field(UserType)
    success = graphene.Boolean()
    message = graphene.String()

    class Arguments:
        """
        Input arguments for the UpgradeAccount mutation.
        """

        id = graphene.String(required=True)

    @classmethod
    def mutate(cls, root, info, id):
        """
        Executes the upgrade account operation.

        Attempts to find a user by `id`. If found, it updates their plan
        to `UserPlan.PRO` if it's not already 'PRO'.

        Args:
            root: The root value for the GraphQL execution (typically None for mutations).
            info: The GraphQL resolve info object, containing context, schema, etc.
            id (str): The unique identifier of the user to upgrade.

        Returns:
            UpgradeAccount: An instance of the mutation with the user data (if found),
                            a boolean indicating success, and a descriptive message.
        """
        try:
            user = User.objects.get(id=id)
        except User.DoesNotExist:
            return UpgradeAccount(
                success=False,
                message=f"User with ID {id} not found.",
            )

        if user.plan == UserPlan.PRO:
            message = "Account is already PRO."
        else:
            user.plan = UserPlan.PRO
            user.save()
            message = "Account successfully upgraded to PRO."

        return UpgradeAccount(
            user=user,
            success=True,
            message=message,
        )


class DowngradeAccount(graphene.Mutation):
    """
    GraphQL mutation to downgrade a user's account plan.

    This mutation allows changing a user's plan to 'HOBBY'.
    It returns the updated user, a success status, and a message indicating the outcome.
    """

    user = graphene.Field(UserType)
    success = graphene.Boolean()
    message = graphene.String()

    class Arguments:
        """
        Input arguments for the DowngradeAccount mutation.
        """

        id = graphene.String(required=True)

    @classmethod
    def mutate(cls, root, info, id):
        """
        Executes the downgrade account operation.

        Attempts to find a user by `id`. If found, it updates their plan
        to `UserPlan.HOBBY` if it's not already 'HOBBY'.

        Args:
            root: The root value for the GraphQL execution (typically None for mutations).
            info: The GraphQL resolve info object, containing context, schema, etc.
            id (str): The unique identifier of the user to downgrade.

        Returns:
            DowngradeAccount: An instance of the mutation with the user data (if found),
                              a boolean indicating success, and a descriptive message.
        """
        try:
            user = User.objects.get(id=id)
        except User.DoesNotExist:
            return DowngradeAccount(
                success=False,
                message=f"User with ID {id} not found.",
            )

        if user.plan == UserPlan.HOBBY:
            message = "Account is already HOBBY."
        else:
            user.plan = UserPlan.HOBBY
            user.save()
            message = "Account successfully downgraded to HOBBY."

        return DowngradeAccount(
            user=user,
            success=True,
            message=message,
        )


class UserMutation(graphene.ObjectType):
    """
    Combines all available GraphQL mutations into a single root mutation type.
    This class serves as the entry point for executing mutations defined in the schema.
    """

    upgrade_account = UpgradeAccount.Field()
    downgrade_account = DowngradeAccount.Field()
