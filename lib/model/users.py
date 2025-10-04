from lib.model.database import Database
from lib.utils.hashing import create_hash, create_salt


class Users:
    def __init__(self):
        database = Database('./databases/database.db')
        self.conn, self.cursor = database.connect_db()

    def login(self, email, password):
        expert = self.cursor.execute('SELECT * FROM deskundigen WHERE email = ?',
                                     (email,)).fetchone()

        if expert and expert['wachtwoord'] == create_hash(password, expert['salt']):
            if expert['status'] == 'GOEDGEKEURD':
                return {"user": expert, "account_type": 'expert'}
            elif expert['status'] == 'NIEUW':
                return "Uw registratie is in behandeling."
            elif expert['status'] == 'AFGEKEURD':
                return "Uw registratie is afgekeurd."

        admin = self.cursor.execute('SELECT * FROM beheerders WHERE email = ?',
                                    (email,)).fetchone()

        if admin and admin['wachtwoord'] == create_hash(password, admin['salt']):
            return {"user": admin, "account_type": 'admin'}
        else:
            return None


    def admin_create(self, first_name, last_name, email, password):
        salt = create_salt()
        password_hash = create_hash(password, salt)
        self.cursor.execute('INSERT into beheerders (voornaam, achternaam, email, wachtwoord, salt) VALUES (?, ?, ?, ?, ?)',
                            (first_name, last_name, email, password_hash, salt))
        self.conn.commit()
        return True


    def get_admins(self):
        admins = self.cursor.execute('SELECT * FROM beheerders').fetchall()
        return admins


    def get_single_admin(self, admin_id):
        admin = self.cursor.execute('SELECT * FROM beheerders WHERE beheerder_id = ?', (admin_id,)).fetchone()
        return dict(admin)


    def admin_edit(self, admin_id, first_name, last_name, email, password):
        if password:
            salt = create_salt()
            password_hash = create_hash(password, salt)
            self.cursor.execute('UPDATE beheerders '
                                'SET voornaam = ?, achternaam = ?, email = ?, wachtwoord = ?, salt = ?  '
                                'WHERE beheerder_id = ?', (first_name, last_name, email, password_hash, salt, admin_id))
        else:
            self.cursor.execute('UPDATE beheerders '
                                'SET voornaam = ?, achternaam = ?, email = ?'
                                'WHERE beheerder_id = ?', (first_name, last_name, email, admin_id))
        self.conn.commit()
        return True


    def admin_delete(self, admin_id):
        self.cursor.execute('DELETE FROM beheerders WHERE beheerder_id = ?', (admin_id,))
        self.conn.commit()
        return True


    def get_admin_by_email(self, email):
        self.cursor.execute("SELECT * FROM beheerders WHERE email = ?", (email,))
        return self.cursor.fetchone()
