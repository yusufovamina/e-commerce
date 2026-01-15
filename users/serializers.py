"""
Serializers for user app.
"""
from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from .models import UserProfile, Address

User = get_user_model()


class AddressSerializer(serializers.Serializer):
    """Serializer for address embedded document."""
    street_address = serializers.CharField(max_length=200)
    city = serializers.CharField(max_length=100)
    state = serializers.CharField(max_length=100)
    postal_code = serializers.CharField(max_length=20)
    country = serializers.CharField(max_length=100, default='USA')
    is_default = serializers.BooleanField(default=False)
    address_type = serializers.ChoiceField(choices=['HOME', 'WORK', 'OTHER'], default='HOME')


class UserRegistrationSerializer(serializers.ModelSerializer):
    """Serializer for user registration."""
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)
    
    class Meta:
        model = User
        fields = ('email', 'password', 'password2', 'first_name', 'last_name', 'phone_number')
        extra_kwargs = {
            'first_name': {'required': True},
            'last_name': {'required': True},
        }
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        # Create user profile in MongoDB
        UserProfile.objects.create(user_id=user.id)
        return user


class UserSerializer(serializers.ModelSerializer):
    """Serializer for user details."""
    full_name = serializers.ReadOnlyField()
    
    class Meta:
        model = User
        fields = ('id', 'email', 'first_name', 'last_name', 'full_name', 
                  'phone_number', 'role', 'date_joined', 'is_active')
        read_only_fields = ('id', 'role', 'date_joined', 'is_active')


class UserProfileSerializer(serializers.Serializer):
    """Serializer for user profile with addresses."""
    user = UserSerializer(read_only=True)
    addresses = AddressSerializer(many=True)
    avatar_url = serializers.URLField(required=False, allow_null=True)
    bio = serializers.CharField(max_length=500, required=False, allow_blank=True)
    preferences = serializers.DictField(required=False)
    
    def update(self, instance, validated_data):
        """Update user profile."""
        addresses_data = validated_data.pop('addresses', None)
        
        if addresses_data is not None:
            # Convert to Address embedded documents
            addresses = []
            for addr_data in addresses_data:
                address = Address(**addr_data)
                addresses.append(address)
            instance.addresses = addresses
        
        for key, value in validated_data.items():
            setattr(instance, key, value)
        
        instance.save()
        return instance


class ChangePasswordSerializer(serializers.Serializer):
    """Serializer for password change."""
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True, validators=[validate_password])
    new_password2 = serializers.CharField(required=True)
    
    def validate(self, attrs):
        if attrs['new_password'] != attrs['new_password2']:
            raise serializers.ValidationError({"new_password": "Password fields didn't match."})
        return attrs


