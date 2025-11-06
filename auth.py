import bcrypt
import os

import bcrypt

def hash_password(plain_text_password):
	plain_text_password = "omega123"
	password_bytes = plain_text_password.encode('utf-8')
	salt = bcrypt.gensalt()
	hashed_password = bcrypt.hashpw(password_bytes, salt)
	print(plain_text_password)
	print(hashed_password)
	return hashed_password
