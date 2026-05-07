users = {
    "admin": "1234",
    "user": "password"
}

def login_user(username, password):

    if username in users and users[username] == password:

        return {
            "status": "success",
            "message": "Login Successful"
        }

    return {
        "status": "failed",
        "message": "Invalid Credentials"
    }