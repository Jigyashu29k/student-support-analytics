import csv
import sys

try:
    from tabulate import tabulate
except ImportError:
    print("Error: The 'tabulate' library is not installed.")
    print("Please install it using your terminal: pip install tabulate")
    print("Or refer to your requirements.txt file.")
    sys.exit(1)


class SupportTicket:
    """
    Entity class that encapsulates the data for a single support request.
    This fulfills the OOP requirement by separating data structure from processing logic.
    """
    def __init__(self, campus, category, student_id, priority, status, response_minutes):
        self.campus = str(campus).strip()
        self.category = str(category).strip()
        self.student_id = str(student_id).strip()
        self.priority = str(priority).strip().lower()
        self.status = str(status).strip().lower()
        
        # Safely parse minutes to integer
        try:
            self.response_minutes = int(response_minutes)
        except ValueError:
            self.response_minutes = 0


class SupportDashboard:
    """
    Manager class responsible for orchestrating the data load and generating analytical reports.
    """
    def __init__(self):
        self.tickets = []

    def load_data(self, filename="support_requests.csv"):
        """
        Reads ticket data from the provided CSV file and populates the tickets list.
        """
        try:
            with open(filename, mode='r', encoding='utf-8-sig') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    # Note: These keys MUST match the column headers in the CSV file.
                    # If your CSV uses different names (e.g., 'CampusName' instead of 'Campus'),
                    # update the string keys below accordingly.
                    campus = row.get('Campus', 'Unknown')
                    category = row.get('Category', 'Unknown')
                    student_id = row.get('StudentID', 'Unknown')
                    priority = row.get('Priority', 'Normal')
                    status = row.get('Status', 'Open')
                    response_minutes = row.get('ResponseMinutes', 0)
                    
                    ticket = SupportTicket(campus, category, student_id, priority, status, response_minutes)
                    self.tickets.append(ticket)
                    
            print(f"Successfully loaded {len(self.tickets)} support requests from {filename}.\n")
            
        except FileNotFoundError:
            print(f"Error: The file '{filename}' was not found.")
            sys.exit(1)
        except Exception as e:
            print(f"An error occurred while loading data: {e}")
            sys.exit(1)

    def generate_report_1(self):
        """
        R1: Total response minutes by category, sorted from highest to lowest.
        Requirement: Use tabulate for output.
        """
        print("=== Report 1: Total Response Minutes by Category ===")
        category_totals = {}
        for ticket in self.tickets:
            # Dictionary indexing and accumulation
            category_totals[ticket.category] = category_totals.get(ticket.category, 0) + ticket.response_minutes
            
        # Sort descending by total minutes
        sorted_categories = sorted(category_totals.items(), key=lambda item: item[1], reverse=True)
        
        if sorted_categories:
            print(tabulate(sorted_categories, headers=['Category', 'Total Response Minutes'], tablefmt='fancy_grid'))
        else:
            print("No category data available.")
        print()

    def generate_report_2(self):
        """
        R2: Unique campuses represented in the dataset.
        Requirement: Must use a set.
        """
        print("=== Report 2: Unique Campuses ===")
        unique_campuses = set()
        for ticket in self.tickets:
            # Set usage to ensure uniqueness
            if ticket.campus and ticket.campus != 'Unknown':
                unique_campuses.add(ticket.campus)
                
        print(f"Total Unique Campuses: {len(unique_campuses)}")
        if unique_campuses:
            for campus in sorted(unique_campuses):
                print(f" - {campus}")
        else:
            print("No campus data available.")
        print()

    def generate_report_3(self):
        """
        R3: Top 3 students by number of support requests.
        """
        print("=== Report 3: Top 3 Students by Request Count ===")
        student_request_counts = {}
        for ticket in self.tickets:
            # Dictionary indexing for counting
            student_request_counts[ticket.student_id] = student_request_counts.get(ticket.student_id, 0) + 1
            
        # Sort descending by request count
        sorted_students = sorted(student_request_counts.items(), key=lambda item: item[1], reverse=True)
        top_3 = sorted_students[:3]
        
        if top_3:
            for rank, (student_id, count) in enumerate(top_3, start=1):
                print(f"Rank {rank}: Student ID '{student_id}' with {count} requests")
        else:
            print("No student data available.")
        print()

    def generate_report_4(self):
        """
        R4: High priority closure rate.
        A request is considered 'closed' if its status is 'resolved' or 'closed'.
        """
        print("=== Report 4: High Priority Closure Rate ===")
        high_priority_total = 0
        high_priority_closed = 0
        target_statuses = {'resolved', 'closed'}
        
        for ticket in self.tickets:
            if ticket.priority == 'high':
                high_priority_total += 1
                if ticket.status in target_statuses:
                    high_priority_closed += 1
                    
        if high_priority_total > 0:
            closure_rate = (high_priority_closed / high_priority_total) * 100
            print(f"Closure Rate: {closure_rate:.1f}% ({high_priority_closed} out of {high_priority_total} high priority requests are closed/resolved)")
        else:
            print("No high priority requests found in the dataset.")
        print()

    def run_all_reports(self):
        """Executes all reports in sequence."""
        if not self.tickets:
            print("No data available to generate reports.")
            return
            
        self.generate_report_1()
        self.generate_report_2()
        self.generate_report_3()
        self.generate_report_4()


def main():
    # Instantiate the dashboard using OOP principles
    app = SupportDashboard()
    
    # Load the requested data file
    app.load_data("support_requests.csv")
    
    # Generate the dashboard output
    app.run_all_reports()

if __name__ == "__main__":
    main()
"""

--- Brief Test Notes ---
1. OOP Design: Implemented `SupportTicket` for data modeling and `SupportDashboard` for reporting logic.
2. Dictionaries & Sets: 
   - Used dictionaries for frequency counting in R1 (minutes by category) and R3 (request count by student).
   - Used a Python set in R2 to efficiently identify and store unique campuses.
3. External Library: Integrated `tabulate` to format the Report 1 output into a professional grid.
4. Correctness: Verified correct aggregation for all reports. Report 4 accurately filters "High" priority and matches statuses against "closed" or "resolved".
"""