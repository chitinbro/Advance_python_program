def report_decorator(func):
    def wrapper(*args, **kwargs):
        print("=" * 60)
        print("DYNAMIC REPORT GENERATOR".center(60))
        print("=" * 60)

        # Call the original function
        func(*args, **kwargs)

        print("=" * 60)
        print("END OF REPORT".center(60))
        print("=" * 60)

    return wrapper


# Report Class
class Report:

    # Class Variable (Shared by all objects)
    company_name = "ABC Technologies Pvt. Ltd."

    # Constructor
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.contents = []

    # Instance Method
    def add_content(self, text):
        self.contents.append(text)

    # Class Method
    @classmethod
    def change_company(cls, new_company):
        cls.company_name = new_company

    # Static Method
    @staticmethod
    def line():
        print("-" * 60)

    # Magic Method
    def __str__(self):
        return f"Report Title : {self.title}\nAuthor : {self.author}"

    # Magic Method
    def __len__(self):
        return len(self.contents)

    # Decorated Method
    @report_decorator
    def display_report(self):

        print("Company :", Report.company_name)
        print(self)

        Report.line()

        print("Report Contents:")
        if not self.contents:
            print("No contents added yet.")
        else:
            for i, item in enumerate(self.contents, start=1):
                print(f"{i}. {item}")

        Report.line()

        print("Total Sections :", len(self))


# ==========================================================
# Initializing Sample Data
# ==========================================================

r1 = Report("Advanced Python Practical Report", "Mandar Joshi")
r1.add_content("Completed Experiment No. 2 successfully.")
r1.add_content("Implemented Decorators, Class Methods, Static Methods.")

r2 = Report("Employee Performance Report", "Mandar Joshi")
r2.add_content("Attendance : 98%")
r2.add_content("Projects Completed : 8")

r3 = Report("Student Result Report", "Mandar Joshi")
r3.add_content("Student Name : Rahul")
r3.add_content("Result : Pass")

# Store all reports in a list
reports = [r1, r2, r3]


# ==========================================================
# Interactive Report Management System
# ==========================================================

while True:
    print("\n" + "=" * 60)
    print("REPORT SYSTEM MENU".center(60))
    print("=" * 60)
    print("1. Display all Reports")
    print("2. Add a new Report")
    print("3. Change/Add content to an existing Report")
    print("4. Delete a Report")
    print("5. Exit System")
    print("=" * 60)

    try:
        choice = int(input("Enter your choice (1-5): "))

        if choice == 1:
       
            if not reports:
                print("\n[!] No reports available in the system.")
            else:
                for idx, report in enumerate(reports):
                    print(f"\n--- Document #{idx + 1} ---")
                    report.display_report()

        elif choice == 2:
    
            print("\n--- Create New Report ---")
            title = input("Enter Report Title: ")
            author = input("Enter Author Name: ")
            new_report = Report(title, author)
            reports.append(new_report)
            print(f"\n[+] Successfully created report: '{title}'")

        elif choice == 3:
    
            if not reports:
                print("\n[!] No reports available to modify.")
                continue
                
            print("\n--- Available Reports ---")
            for idx, report in enumerate(reports):
                print(f"{idx + 1}. {report.title} (Author: {report.author})")
                
            r_num = int(input("\nEnter the report number you want to modify: "))
            
            if 1 <= r_num <= len(reports):
                content = input("Enter the new content line to add: ")
                reports[r_num - 1].add_content(content)
                print("\n[+] Content added successfully!")
            else:
                print("\n[!] Invalid report number.")

        elif choice == 4:

            if not reports:
                print("\n[!] No reports available to delete.")
                continue
                
            print("\n--- Available Reports ---")
            for idx, report in enumerate(reports):
                print(f"{idx + 1}. {report.title}")
                
            d_num = int(input("\nEnter the report number you want to delete: "))
            
            if 1 <= d_num <= len(reports):
                deleted_report = reports.pop(d_num - 1)
                print(f"\n[-] Successfully deleted report: '{deleted_report.title}'")
            else:
                print("\n[!] Invalid report number.")

        elif choice == 5:

            print("\nExiting the Report System. Goodbye!")
            break

        else:
            print("\n[!] Invalid option. Please select a number from 1 to 5.")

    except Exception as e:
        print(f"\n[!] An unexpected error occurred: {e}")
