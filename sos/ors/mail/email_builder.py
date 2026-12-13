class EmailBuilder:

    @staticmethod
    def sign_up(obj):
        msg = ""
        msg += "Welcome to ORS!\n"
        msg += "Your registration was successfully.\n\n"
        msg += f"Login ID: {obj.login_id}\n"
        msg += f"Password: {obj.password}\n\n"
        msg += "Log in at: https://www.raysedtech.com/\n"
        msg += "Please change your password after first login for security.\n"
        return msg

    @staticmethod
    def change_password(obj):
        msg = ""
        msg +=  "Password Changed Successfully\n"
        msg += f"Hi {obj.first_name} {obj.last_name}, your password has been updated.\n\n"
        msg += f"Login ID: {obj.login_id}\n"
        msg += f"New Password: {obj.password}\n"
        return msg

    @staticmethod
    def forgot_password(obj):
        msg = ""
        msg += "Password Recovery\n"
        msg += f"Hi {obj.first_name} {obj.last_name}, here are your login details:\n\n"
        msg += f"Login_ID: {obj.login_id}\n"
        msg += f"Password: {obj.password}\n"
        return msg

