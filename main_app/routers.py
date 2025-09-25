

class AuthRouter:

    """
    Router para enviar los modelos de usuarios a la base auth_db.
    """
    
    def db_for_read(self, model, **hints):
        if model._meta.app_label == 'Usuarios':
            return 'auth_db'
        return None

    def db_for_write(self, model, **hints):
        if model._meta.app_label == 'Usuarios':
            return 'auth_db'
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if app_label == 'Usuarios' and db != 'auth_db':
            return False
        return None

    def allow_relation(self, obj1, obj2, **hints):
        # Permitir relaciones entre modelos de 'default' y 'auth_db'
        if obj1._state.db in ['default', 'auth_db'] and obj2._state.db in ['default', 'auth_db']:
            return True
        return None