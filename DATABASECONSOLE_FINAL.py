#first step is to import required libraries. pyodbc is used to as a transalator with the SQL Database. sys is used to terminate the app if the connection fails
import pyodbc
import sys

class aviation_maint: #-- class is python's version of object oriented programming
    def __init__(self):
        self.conn_str = ("Driver={SQL Server};Server=.\\SQLEXPRESS;""Database=Helo_maintenance;Trusted_Connection=True;") #--python will not connect wihtout 'Driver={SQL Server}

        try: #-- use exception handling to open database if connection is established.
            self.conn = pyodbc.connect(self.conn_str)
            self.cursor = self.conn.cursor()
            print("Successful connection")
        except pyodbc.Error as e:
            print(f"Error Details: {e}")
            sys.exit(1)  # if connection fails the current app will terminate and print the error details from the SQL file

    def display_menu(self): #-- shows a menu of the required statements
        print()
        print("Maintenance Menu")
        print("1. View All Aircraft (READ)")
        print("2. Add New Component (CREATE)")
        print("3. Update Aircraft Flight Hours (UPDATE)")
        print("4. Delete a Component (DELETE)")
        print("5. Maintenance Inspection Log (JOIN & GROUP BY)")
        print("6. Exit")

    def read_aircraft(self): #--- this function only pulls data from the SQL file and outputs each row with a for loop
        print()
        print("List of Aircraft")
        self.cursor.execute("SELECT buno, tail_Number, flight_hours, helo_model FROM maint.aircraft") #--.execute grabs data
        rows = self.cursor.fetchall() #-- >fetchall()stores data in a list for python
        for row in rows:
            print(f"BuNo: {row.buno} | Tail: {row.tail_Number} | Hours: {row.flight_hours} | Model: {row.helo_model}")

    def read_components(self):
        self.cursor.execute("SELECT part_number, component_name, serial_number FROM maint.component")
        rows = self.cursor.fetchall()
        for row in rows:
            print(f"Part Number: {row.part_number} | Component: {row.component_name} | S/N: {row.serial_number}")

    def add_component(self):
        print()
        print("Add Component")
        self.read_components()
        part_num = input("Enter Part Number: ")
        comp_name = input("Enter Component Name: ")
        serial_num = input("Enter Serial Number if available: ")
        try:
            if serial_num == "":   #--since the SN can be null, if no input is given the SN defaults to None else it converts the input to an integer
                serial_num = None
            else:
                serial_num = int(serial_num)
        except ValueError:
            print("Invalid Serial Number")

        sql = "INSERT INTO maint.component (part_number, component_name, serial_number) VALUES (?, ?, ?)" #--insert into the database
        try:
            self.cursor.execute(sql, (part_num, comp_name, serial_num))
            self.conn.commit()
            print(f"Component {part_num} ({comp_name}) added. ")
        except pyodbc.Error as e:
            print(f"Database Error: {e}")
            print("Check Datatypes or domain Length before trying again")

    def delete_component(self): #--delete from the database
        print()
        print("Delete Component")
        self.read_components()
        part_num = input("Enter Part Number to delete: ")
        sql = "DELETE FROM maint.component WHERE part_number = ?"
        try:
            self.cursor.execute(sql, (part_num,))
            self.conn.commit()
            if self.cursor.rowcount > 0: #-- if the part number exists the rowcount is greater than 0 therefore part can be deleted from DB
                print(f"Component {part_num} removed.")
            else:
                print(f"Error: Component {part_num} not found.") #--Else if part does not exist rowcount == 0 therefore there is nothing to delete
        except pyodbc.Error as e: #-- exception catches if part is being used in another table
            print(f"Database Error: {e}")
            print("Component currently used in maintenance action.")

    def update_hours(self):
        print()
        print("Update Flight Hours")
        self.read_aircraft() #--lists AC so which AC are available to update
        buno = input("Enter Aircraft Buno to update: ")
        new_hours = input("Enter new total flight hours: ")
        sql = "UPDATE maint.aircraft SET flight_hours = ? WHERE buno = ?" #-- update commands in SQL
        try:
            self.cursor.execute(sql, (new_hours, buno))
            self.conn.commit()
            if self.cursor.rowcount > 0: #-- if the buno exists in the table we can update with the new flight hours
                print(f"Aircraft {buno} | {new_hours} hours.")
            else:
                print(f"Aircraft {buno} not found.")
        except pyodbc.Error as e: #--exception handling is best way to make sure parameters are being met without crashing the code
            print(f"Database Error: {e}")

    def inspection_log(self):
        print()
        print("Inspection Log") #-- basic SQL statement for selecting the information we want in our rows when we join the tables. We group the Rate and last name with the amount of mafs they have inspected.
        sql = """  
            SELECT m.rate, m.last_name, COUNT(a.maf_id) as inspections
            FROM maint.maintainer m
            JOIN maint.action_taken a ON m.maintainer_id = a.inspected_by
            GROUP BY m.rate, m.last_name
        """
        try:
            self.cursor.execute(sql)
            rows = self.cursor.fetchall()
            print(f"{'Supervisor':<19}| {'MAFs inspected'}")
            for row in rows:
                print(f"{row.rate} {row.last_name:<15}| {row.inspections}")
        except pyodbc.Error as e:
            print(f"Database Error: {e}")

    def run(self):
        # Meets requirement: The menu must allow the user to repeatedly perform actions until they choose to exit
        while True:
            self.display_menu()
            choice = input("Select an action (1-6): ")

            if choice == '1':
                self.read_aircraft()
            elif choice == '2':
                self.add_component()
            elif choice == '3':
                self.update_hours()
            elif choice == '4':
                self.delete_component()
            elif choice == '5':
                self.inspection_log()
            elif choice == '6':
                print("Closing application...")
                self.cursor.close()
                self.conn.close()
                break
            else:
                print("Invalid selection. Please enter a number between 1 and 6.")


def main():
    console = aviation_maint()
    console.run()

main()
