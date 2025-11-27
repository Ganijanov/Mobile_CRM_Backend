from rest_framework import serializers
from ..models import User
from .model_owner import  OwnerProfile
from .model_manager import ManagerProfile
from .model_seller import SellerProfile



class OwnerProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = OwnerProfile
        fields = ["company_name", "multi_store_enabled"]


class ManagerProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = ManagerProfile
        fields = ["store_id", "permissions"]


class SellerProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = SellerProfile
        fields = ["salary", "rating", "punctuality", "store_id"]



class UserSerializer(serializers.ModelSerializer):
    owner_profile = OwnerProfileSerializer(read_only=True)
    manager_profile = ManagerProfileSerializer(read_only=True)
    seller_profile = SellerProfileSerializer(read_only=True)

    class Meta:
        model = User
        fields = [
            "id", "full_name", "phone", "email",
            "role", "is_active",
            "owner_profile",
            "manager_profile",
            "seller_profile",
        ]


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["full_name", "phone", "password", "role"]

    def create(self, validated_data):
        role = validated_data.get("role")
        user = User.objects.create_user(**validated_data)

        if role == "owner":
            OwnerProfile.objects.create(user=user)

        elif role == "manager":
            ManagerProfile.objects.create(user=user)

        elif role == "seller":
            SellerProfile.objects.create(user=user)

        return user
