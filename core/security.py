class Security:

    def __init__(self):
        self.permissions = {}

    def allow(self, permission):
        self.permissions[permission] = True

    def deny(self, permission):
        self.permissions[permission] = False

    def check(self, permission):
        return self.permissions.get(permission, False)