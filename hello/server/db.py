import sqlite3
import os

class DatabaseManager:
    def __init__(self, db_path=None):
        if db_path is None:
            # 创建db目录（如果不存在）
            db_dir = os.path.join(os.path.dirname(__file__), '../db')
            os.makedirs(db_dir, exist_ok=True)
            self.db_path = os.path.join(db_dir, 'users.db')
        else:
            self.db_path = db_path
        self.conn = None
        self.cursor = None
        self.init_db()

    def connect(self):
        """连接到SQLite数据库"""
        self.conn = sqlite3.connect(self.db_path)
        self.cursor = self.conn.cursor()

    def close(self):
        """关闭数据库连接"""
        if self.cursor:
            try:
                self.cursor.close()
                self.cursor = None
            except:
                pass
        if self.conn:
            try:
                self.conn.close()
                self.conn = None
            except:
                pass

    def init_db(self):
        """初始化数据库，创建users表"""
        self.connect()
        try:
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    phone TEXT NOT NULL
                )
            ''')
            self.conn.commit()
        finally:
            self.close()

    def create_user(self, name, email, phone):
        """创建新用户"""
        self.connect()
        try:
            self.cursor.execute(
                'INSERT INTO users (name, email, phone) VALUES (?, ?, ?)',
                (name, email, phone)
            )
            user_id = self.cursor.lastrowid
            self.conn.commit()
            # 直接返回新创建的用户信息，不调用get_user方法
            return {
                'id': user_id,
                'name': name,
                'email': email,
                'phone': phone
            }
        finally:
            self.close()

    def get_user(self, user_id):
        """根据ID获取用户"""
        self.connect()
        try:
            self.cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
            user = self.cursor.fetchone()
            if user:
                return {
                    'id': user[0],
                    'name': user[1],
                    'email': user[2],
                    'phone': user[3]
                }
            return None
        finally:
            self.close()

    def get_all_users(self):
        """获取所有用户"""
        self.connect()
        try:
            self.cursor.execute('SELECT * FROM users')
            users = self.cursor.fetchall()
            return [
                {
                    'id': user[0],
                    'name': user[1],
                    'email': user[2],
                    'phone': user[3]
                }
                for user in users
            ]
        finally:
            self.close()

    def delete_user(self, user_id):
        """删除用户"""
        self.connect()
        try:
            self.cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))
            affected_rows = self.cursor.rowcount
            self.conn.commit()
            return affected_rows > 0
        finally:
            self.close()

# 单例模式，方便全局使用
db_manager = DatabaseManager()