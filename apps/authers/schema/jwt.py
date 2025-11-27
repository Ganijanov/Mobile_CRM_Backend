from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Base
        token["role"] = user.role
        token["full_name"] = user.full_name

        # Inject profile info
        if user.role == "owner":
            profile = user.owner_profile
            token["multi_store_enabled"] = profile.multi_store_enabled

        elif user.role == "manager":
            profile = user.manager_profile
            token["store_id"] = profile.store_id
            token["permissions"] = profile.permissions

        elif user.role == "seller":
            profile = user.seller_profile
            token["store_id"] = profile.store_id
            token["salary"] = str(profile.salary)
            token["rating"] = profile.rating
            token["punctuality"] = profile.punctuality

        return token
