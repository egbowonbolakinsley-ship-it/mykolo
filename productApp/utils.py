

def user_is_staff(user):
    return user.is_authenticated and user.is_staff
    