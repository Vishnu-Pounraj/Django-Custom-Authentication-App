from django.db import models
from django.contrib.auth.models import AbstractBaseUser , BaseUserManager , PermissionsMixin

# --> BaseUserManager is used for customize usermodel in django.

'''--> 1. Create a class for creating standard user by custom user model
            and SuperUser model by custom model.'''


class CustomUserManager(BaseUserManager):

    # create a function of custom models for creating User in DB .

    def create_user(self , email , password = None , **extra_fields):  # password should be set to None as default.

        if not email:
            raise ValueError(" You must have to enter your Email !..")       
        email = self.normalize_email(email)
        user  = self.model(email = email , **extra_fields)

        user.set_password(password)
        user.save(using = self._db)
        return user
    
    # create function of custom models for creating superuser in DB.

    def create_superuser(self , email , password = None , **extra_fields):
        extra_fields.setdefault('is_staff' , True)
        extra_fields.setdefault('is_superuser' , True)
        return self.create_user(email , password , **extra_fields)
    

class CustomUser(AbstractBaseUser , PermissionsMixin):
    first_name     =  models.CharField(max_length = 50 , blank = True)
    last_name      =  models.CharField(max_length = 50 , blank = True)
    username       =  models.CharField(max_length = 100 , unique = True)
    email          =  models.EmailField(unique = True)

    # ** extra_fields :

    is_active      = models.BooleanField(default = True)
    is_staff       = models.BooleanField(default = True)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.email

    
    


