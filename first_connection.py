# Import library
import mysql.connector as mydbconnection
from mysql.connector import Error

def connect():
    # Establish connection
    conn = None

    try:
        conn =  mydbconnection.connect(
                database ='classicmodels',
                user='root',
                password='password')
        
        # Perform SQL operations
        if conn.is_connected():
            print('✅ Connected to MySQL DB')

    except Error as e:
        print(f'❌ Error:{e}')

    finally: # finally block runs to make sure files/conn are closed properly
        # Close Connection
        if conn is not None and conn.is_connected():
            conn.close()
            print('🛑 DB Connection closed')

# Module if state
if __name__ == '__main__':
    connect()