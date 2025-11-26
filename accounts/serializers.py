from rest_framework import serializers
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name','email', 'password', 'password2']


    def create(self, validate_data):
        user = User.objects.create_user(
            username=validate_data['username'],
            first_name=validate_data['first_name'],
            last_name=validate_data['last_name'],
            email=validate_data['email'],
            password=validate_data['password'],
        )
        return user 

    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError('Two Passwords Must Be Same')
        return data
        


