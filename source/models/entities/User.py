from werkzeug.security import check_password_hash

class User():
    def __init__(self, id_usuario, id_rol, email, password):
        self.id_usuario = id_usuario
        self.id_rol = id_rol        
        self.email = email
        self.password = password    
        
        
    def check_password(self, hashed_password, password):
        return check_password_hash(hashed_password, password)
    