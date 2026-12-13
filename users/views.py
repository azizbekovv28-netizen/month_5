
import random

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from django.contrib.auth.models import User
from django.contrib.auth import authenticate

from rest_framework.authtoken.models import Token

from .models import UserConfirmation
from .serializers import (
    UserRegisterSerializer,
    UserAuthSerializer,
    UserConfirmSerializer
)


# АВТОРИЗАЦИЯ
@api_view(['POST'])
def authorization_api_view(request):
    # step 0: Validation
    serializer = UserAuthSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    # step 1: Receive data
    username = serializer.validated_data['username']
    password = serializer.validated_data['password']

    # step 2: Authentication
    user = authenticate(username=username, password=password)

    # step 3: Check user
    if user is not None:
        try:
            token = Token.objects.get(user=user)
        except Token.DoesNotExist:
            token = Token.objects.create(user=user)

        return Response(
            data={
                'сообщение': 'Авторизация успешна',
                'ключ': token.key
            },
            status=status.HTTP_200_OK
        )

    return Response(
        data={'ошибка': 'Неверный логин или пароль'},
        status=status.HTTP_401_UNAUTHORIZED
    )


# РЕГИСТРАЦИЯ
@api_view(['POST'])
def registration_api_view(request):
    # step 0: Validation
    serializer = UserRegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    # step 1: Receive data
    username = serializer.validated_data['username']
    password = serializer.validated_data['password']

    # step 2: Create user
    user = User.objects.create_user(
        username=username,
        password=password,
        is_active=False
    )

    # step 3: Generate confirmation code
    code = str(random.randint(100000, 999999))

    # step 4: Create confirmation
    UserConfirmation.objects.create(
        user=user,
        code=code
    )

    # step 5: Return response
    return Response(
        status=status.HTTP_201_CREATED,
        data={
            'сообщение': 'Регистрация прошла успешно. Подтвердите аккаунт.',
            'user_id': user.id,
            'код_подтверждения': code
        }
    )


# ПОДТВЕРЖДЕНИЕ ПОЛЬЗОВАТЕЛЯ
@api_view(['POST'])
def confirm_api_view(request):
    # step 0: Validation
    serializer = UserConfirmSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    # step 1: Receive data
    username = serializer.validated_data['username']
    code = serializer.validated_data['code']

    # step 2: Get user
    try:
        user = User.objects.get(username=username)
    except User.DoesNotExist:
        return Response(
            data={'ошибка': 'Пользователь не найден'},
            status=status.HTTP_404_NOT_FOUND
        )

    # step 3: Get confirmation code
    try:
        confirmation = UserConfirmation.objects.get(user=user)
    except UserConfirmation.DoesNotExist:
        return Response(
            data={'ошибка': 'Код подтверждения не найден'},
            status=status.HTTP_404_NOT_FOUND
        )

    # step 4: Check code
    if confirmation.code != code:
        return Response(
            data={'ошибка': 'Неверный код подтверждения'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # step 5: Activate user
    user.is_active = True
    user.save()

    # step 6: Delete confirmation code
    confirmation.delete()

    # step 7: Return response
    return Response(
        data={'сообщение': 'Пользователь успешно подтверждён'},
        status=status.HTTP_200_OK
    )
