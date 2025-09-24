class AuthRouter:
    """
    Router para enviar los modelos de usuarios a la base auth_db.
    """

    def db_for_read(self, model, **hints):
        if model._meta.app_label == 'auth_db':
            return 'auth_db'
        return None

    def db_for_write(self, model, **hints):
        if model._meta.app_label == 'auth_db':
            return 'auth_db'
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if app_label == 'auth_db':
            return False  # no crear migraciones para esa base
        return None
