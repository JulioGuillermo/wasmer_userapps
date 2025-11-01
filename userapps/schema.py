import graphene

from simpleapp.schema import DeployedAppMutation, DeployedAppQuery, UserQuery
from simpleapp.schema.user_schema import UserMutation


class Query(
    UserQuery,
    DeployedAppQuery,
    graphene.ObjectType,
):
    pass


class Mutation(
    UserMutation,
    DeployedAppMutation,
    graphene.ObjectType,
):
    pass


schema = graphene.Schema(query=Query, mutation=Mutation)
