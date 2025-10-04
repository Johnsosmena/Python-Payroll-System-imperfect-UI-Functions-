import sys
import os
import json
from PyQt5.QtWidgets import (
    QApplication, QWidget, QPushButton, QLabel, QLineEdit, QVBoxLayout,
    QHBoxLayout, QMessageBox, QTableWidget, QTableWidgetItem, QFrame,
    QCalendarWidget, QGridLayout, QHeaderView, QMainWindow, QSizePolicy
)
from PyQt5.QtCore import Qt, QRect
from PyQt5.QtGui import QPainter, QColor, QPen, QFont
from PyQt5.QtChart import QChart, QChartView, QLineSeries, QPieSeries, QValueAxis

EMPLOYEE_FILE = "employees.json"

# Utility: Load Employees
def load_employees():
    if not os.path.exists(EMPLOYEE_FILE):
        return {}
    with open(EMPLOYEE_FILE, "r") as f:
        try:
            return json.load(f)
        except Exception:
            return {}

# Utility: Save Employees
def save_employees(data):
    with open(EMPLOYEE_FILE, "w") as f:
        json.dump(data, f, indent=4)


# ------------------ Circular Progress Widget ------------------
class CircularProgressBar(QWidget):
    def __init__(self, value, max_value, title, color):
        super().__init__()
        self.value = value
        self.max_value = max_value if max_value > 0 else 1
        self.title = title
        self.color = color
        self.setMinimumSize(140, 150)
        self.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        rect = QRect(15, 10, 110, 110)
        # Calculate percentage
        percentage = int((self.value / self.max_value) * 100)
        percentage = max(0, min(100, percentage))

        # Background circle
        pen_bg = QPen(QColor('#e6eef8'), 12)
        pen_bg.setCapStyle(Qt.RoundCap)
        painter.setPen(pen_bg)
        painter.drawArc(rect, 0, 360 * 16)

        # Foreground arc
        pen_fg = QPen(QColor(self.color), 12)
        pen_fg.setCapStyle(Qt.RoundCap)
        painter.setPen(pen_fg)
        span = -int((percentage / 100) * 360) * 16
        painter.drawArc(rect, 90 * 16, span)

        # Percentage text
        painter.setPen(QColor('#0f172a'))
        painter.setFont(QFont('Segoe UI', 12, QFont.Bold))
        painter.drawText(rect, Qt.AlignCenter, f"{percentage}%")

        # Title
        painter.setFont(QFont('Segoe UI', 9))
        painter.setPen(QColor('#334155'))
        painter.drawText(0, rect.bottom() + 10, self.width(), 30, Qt.AlignCenter, self.title)


# ------------------ Main Selection Window ------------------
class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SAL SURE - Select Position")
        self.setGeometry(400, 200, 420, 320)

        layout = QVBoxLayout()
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(16)

        title = QLabel("SAL SURE Payroll System")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 22px; font-weight: 700; color: #0f172a;")
        layout.addWidget(title)

        subtitle = QLabel("Payroll Management • Dashboard")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("color: #475569; font-size: 12px;")
        layout.addWidget(subtitle)

        self.admin_btn = QPushButton("Admin Portal")
        self.admin_btn.setObjectName("primaryBtn")
        self.admin_btn.setFixedHeight(44)
        self.admin_btn.clicked.connect(self.open_admin_login)
        layout.addWidget(self.admin_btn)

        self.emp_btn = QPushButton("Employee Portal")
        self.emp_btn.setObjectName("secondaryBtn")
        self.emp_btn.setFixedHeight(44)
        self.emp_btn.clicked.connect(self.open_employee_login)
        layout.addWidget(self.emp_btn)

        spacer = QWidget()
        spacer.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        layout.addWidget(spacer)

        self.setLayout(layout)
        self.setStyleSheet(self.style())

    def style(self):
        return """
            QWidget {
                background-color: #f8fafc;
                font-family: 'Segoe UI', Arial;
            }
            QLineEdit {
                padding: 8px;
                border: 1px solid #e2e8f0;
                border-radius: 8px;
                background-color: white;
            }
            QPushButton {
                padding: 10px;
                border-radius: 10px;
                font-size: 14px;
                font-weight: 600;
            }
            QPushButton#primaryBtn {
                background-color: #4f46e5;
                color: white;
            }
            QPushButton#primaryBtn:hover {
                background-color: #4338ca;
            }
            QPushButton#secondaryBtn {
                background-color: #06b6d4;
                color: white;
            }
            QPushButton#secondaryBtn:hover {
                background-color: #0891b2;
            }
        """

    def open_admin_login(self):
        self.admin_window = AdminLogin()
        self.admin_window.show()
        self.close()

    def open_employee_login(self):
        self.employee_window = EmployeeLogin()
        self.employee_window.show()
        self.close()


# ------------------ Admin Login ------------------
class AdminLogin(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Admin Login")
        self.setGeometry(400, 200, 420, 320)
        layout = QVBoxLayout()
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(12)

        title = QLabel("🔑 Admin Login")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 18px; font-weight: 700; color: #0f172a;")
        layout.addWidget(title)

        self.username = QLineEdit()
        self.username.setPlaceholderText("Username")
        layout.addWidget(self.username)

        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.password)

        self.login_btn = QPushButton("Log In")
        self.login_btn.setObjectName("primaryBtn")
        self.login_btn.setFixedHeight(44)
        self.login_btn.clicked.connect(self.check_login)
        layout.addWidget(self.login_btn)

        self.back_btn = QPushButton("← Back")
        self.back_btn.setObjectName("secondaryBtn")
        self.back_btn.setFixedHeight(36)
        self.back_btn.clicked.connect(self.go_back)
        layout.addWidget(self.back_btn)

        self.setLayout(layout)
        self.setStyleSheet(MainWindow().style())

    def check_login(self):
        if (self.username.text().strip() == "admin" and self.password.text() in ("123", "admin123")):
            self.dashboard = DashboardWindow(self.username.text().strip())
            self.dashboard.show()
            self.close()
        else:
            QMessageBox.warning(self, "Error", "Invalid Admin Credentials")

    def go_back(self):
        self.main = MainWindow()
        self.main.show()
        self.close()


# ------------------ Dashboard (replaces AdminPanel) ------------------
class DashboardWindow(QMainWindow):
    def __init__(self, username):
        super().__init__()
        self.username = username
        self.setWindowTitle("Admin Payroll Dashboard")
        self.setGeometry(160, 80, 1200, 720)

        # load employees
        self.employees = load_employees()
        if not isinstance(self.employees, dict):
            self.employees = {}

        # central widget
        main_widget = QWidget()
        main_layout = QHBoxLayout()
        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Sidebar
        sidebar = self.create_sidebar()
        main_layout.addWidget(sidebar, 0)

        # Content area
        self.content_area = QWidget()
        self.content_area.setStyleSheet("background-color: #f8fafc;")
        self.content_layout = QVBoxLayout()
        self.content_layout.setContentsMargins(24, 20, 24, 20)
        self.content_layout.setSpacing(16)
        self.content_area.setLayout(self.content_layout)
        main_layout.addWidget(self.content_area, 1)

        # header + start dashboard
        self.show_dashboard_view()

        # global window style
        self.setStyleSheet("""
            QMainWindow { background-color: #eef2ff; }
            QLabel { color: #0f172a; }
            QPushButton { cursor: pointer; }
        """)

    def create_sidebar(self):
        frame = QFrame()
        frame.setFixedWidth(260)
        frame.setStyleSheet("background-color: white; border-right: 1px solid #e6eef8;")
        layout = QVBoxLayout()
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(12)

        logo = QLabel("💰 SAL SURE")
        logo.setStyleSheet("font-size: 18px; font-weight: 800; color: #0f172a;")
        layout.addWidget(logo)

        sub = QLabel("Payroll Management")
        sub.setStyleSheet("font-size: 11px; color: #475569;")
        layout.addWidget(sub)

        layout.addSpacing(12)

        self.btn_dashboard = QPushButton("📊 Dashboard")
        self.btn_dashboard.setFixedHeight(40)
        self.btn_dashboard.clicked.connect(self.show_dashboard_view)
        layout.addWidget(self.btn_dashboard)

        self.btn_manage = QPushButton("💼 Manage Payroll")
        self.btn_manage.setFixedHeight(40)
        self.btn_manage.clicked.connect(self.show_manage_view)
        layout.addWidget(self.btn_manage)

        self.btn_employees = QPushButton("👥 Employee Data")
        self.btn_employees.setFixedHeight(40)
        self.btn_employees.clicked.connect(self.show_employees_view)
        layout.addWidget(self.btn_employees)

        layout.addStretch()

        user_label = QLabel(f"👤 {self.username}")
        user_label.setStyleSheet("color: #475569;")
        layout.addWidget(user_label)

        frame.setLayout(layout)
        return frame

    # --- Views management ---
    def clear_content(self):
        # remove everything from content layout
        while self.content_layout.count():
            item = self.content_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

    def show_dashboard_view(self):
        self.clear_content()

        # top header row
        header_row = QHBoxLayout()
        header_row.setSpacing(8)
        search = QLineEdit()
        search.setPlaceholderText("Search employees, departments, payroll...")
        search.setFixedHeight(36)
        search.setStyleSheet("background-color: white;")
        header_row.addWidget(search)
        header_row.addStretch()
        notify = QPushButton("🔔")
        notify.setFixedSize(36, 36)
        notify.setStyleSheet("border-radius: 8px; background-color: white;")
        header_row.addWidget(notify)
        logout_btn = QPushButton("Logout")
        logout_btn.setFixedHeight(36)
        logout_btn.clicked.connect(self.logout)
        header_row.addWidget(logout_btn)
        header_widget = QWidget()
        header_widget.setLayout(header_row)
        self.content_layout.addWidget(header_widget)

        # Welcome + actions
        top = QHBoxLayout()
        welcome = QLabel(f"Welcome back, {self.username}! 👋")
        welcome.setStyleSheet("font-size:20px; font-weight:700;")
        top.addWidget(welcome)
        top.addStretch()
        add_emp_btn = QPushButton("＋ Add Employee")
        add_emp_btn.setFixedHeight(36)
        add_emp_btn.clicked.connect(self.show_manage_view)
        top.addWidget(add_emp_btn)
        top_widget = QWidget()
        top_widget.setLayout(top)
        self.content_layout.addWidget(top_widget)

        # Stats row: circular widgets + cards
        stats_row = QHBoxLayout()
        stats_row.setSpacing(14)

        total_employees = len(self.employees)
        active = sum(1 for e in self.employees.values() if e.get("status", "Active") == "Active")
        inactive = max(0, total_employees - active)
        pending_pay = sum(1 for e in self.employees.values() if e.get("pending", False))

        cpb_active = CircularProgressBar(active, max(1, total_employees), "Active Staff", "#4f46e5")
        cpb_inactive = CircularProgressBar(inactive, max(1, total_employees), "Inactive", "#06b6d4")
        stats_row.addWidget(cpb_active)
        stats_row.addWidget(cpb_inactive)

        # small stat cards
        card_total = self.make_colored_card("Total Employees", str(total_employees), "#eef2ff")
        card_pending = self.make_colored_card("Pending Payroll", str(pending_pay), "#fff7ed")
        card_revenue = self.make_colored_card("This Month Payroll", "₱ 0.00", "#ecfdf5")
        stats_row.addWidget(card_total)
        stats_row.addWidget(card_pending)
        stats_row.addWidget(card_revenue)

        stats_widget = QWidget()
        stats_widget.setLayout(stats_row)
        self.content_layout.addWidget(stats_widget)

        # Charts row
        charts_row = QHBoxLayout()
        charts_row.setSpacing(12)
        line = self.create_line_chart()
        pie = self.create_pie_chart()
        charts_row.addWidget(line, 2)
        charts_row.addWidget(pie, 1)
        charts_widget = QWidget()
        charts_widget.setLayout(charts_row)
        self.content_layout.addWidget(charts_widget)

        # lower row: calendar + recent activity
        lower_row = QHBoxLayout()
        cal = QCalendarWidget()
        cal.setFixedHeight(220)
        cal.setStyleSheet("background-color: white; border-radius: 8px;")
        lower_row.addWidget(cal, 1)

        activity_frame = QFrame()
        activity_frame.setStyleSheet("background-color: white; border-radius: 8px;")
        activity_layout = QVBoxLayout()
        activity_layout.setContentsMargins(12, 12, 12, 12)
        activity_layout.addWidget(QLabel("🔔 Recent Activity"))
        last = list(self.employees.values())[-6:]
        if not last:
            activity_layout.addWidget(QLabel("No recent activity"))
        else:
            for e in reversed(last):
                name = e.get("name", "-")
                empid = e.get("id", "-")
                lbl = QLabel(f"{name} — ID: {empid}")
                lbl.setStyleSheet("color: #475569;")
                activity_layout.addWidget(lbl)
        activity_frame.setLayout(activity_layout)
        lower_row.addWidget(activity_frame, 1)

        lower_widget = QWidget()
        lower_widget.setLayout(lower_row)
        self.content_layout.addWidget(lower_widget)

    def make_colored_card(self, title, value, bg):
        w = QFrame()
        w.setFixedSize(220, 110)
        w.setStyleSheet(f"background-color: {bg}; border-radius: 10px;")
        layout = QVBoxLayout()
        layout.setContentsMargins(12, 12, 12, 12)
        t = QLabel(title)
        t.setStyleSheet("font-size: 12px; color: #334155;")
        v = QLabel(value)
        v.setStyleSheet("font-weight:800; font-size:20px; color: #0f172a;")
        layout.addWidget(t)
        layout.addStretch()
        layout.addWidget(v)
        w.setLayout(layout)
        return w

    def create_line_chart(self):
        series = QLineSeries()
        series.append(0, 18000)
        series.append(1, 21000)
        series.append(2, 19500)
        series.append(3, 23000)
        series.append(4, 22000)
        series.append(5, 23350)

        chart = QChart()
        chart.addSeries(series)
        chart.setTitle("Payroll Trend (sample)")
        chart.legend().hide()
        chart.setAnimationOptions(QChart.SeriesAnimations)
        series.setColor(QColor('#4f46e5'))

        axis_x = QValueAxis()
        axis_x.setRange(0, 5)
        axis_x.setLabelFormat("%d")
        axis_x.setTickCount(6)
        chart.addAxis(axis_x, Qt.AlignBottom)
        series.attachAxis(axis_x)

        axis_y = QValueAxis()
        axis_y.setRange(15000, 25000)
        axis_y.setLabelFormat("%d")
        chart.addAxis(axis_y, Qt.AlignLeft)
        series.attachAxis(axis_y)

        view = QChartView(chart)
        view.setRenderHint(QPainter.Antialiasing)
        view.setMinimumHeight(260)
        view.setStyleSheet("background: white; border-radius: 8px;")
        return view

    def create_pie_chart(self):
        dept_count = {}
        for e in self.employees.values():
            d = e.get("department", "Unknown")
            dept_count[d] = dept_count.get(d, 0) + 1

        series = QPieSeries()
        if dept_count:
            for k, v in dept_count.items():
                series.append(k, v)
        else:
            series.append("IT", 2)
            series.append("HR", 1)
            series.append("Finance", 1)

        colors = ['#4f46e5', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6']
        for i, s in enumerate(series.slices()):
            s.setLabelVisible(True)
            s.setColor(QColor(colors[i % len(colors)]))

        chart = QChart()
        chart.addSeries(series)
        chart.setTitle("Department Distribution")
        chart.setAnimationOptions(QChart.SeriesAnimations)
        chart.legend().setAlignment(Qt.AlignRight)

        view = QChartView(chart)
        view.setRenderHint(QPainter.Antialiasing)
        view.setMinimumHeight(260)
        view.setStyleSheet("background: white; border-radius: 8px;")
        return view

    # --- Manage payroll view ---
    def show_manage_view(self):
        self.clear_content()

        header = QHBoxLayout()
        title = QLabel("💼 Manage Payroll")
        title.setStyleSheet("font-size:18px; font-weight:700;")
        header.addWidget(title)
        header.addStretch()
        logout_btn = QPushButton("Logout")
        logout_btn.setFixedHeight(36)
        logout_btn.clicked.connect(self.logout)
        header.addWidget(logout_btn)
        header_widget = QWidget()
        header_widget.setLayout(header)
        self.content_layout.addWidget(header_widget)

        form_layout = QGridLayout()
        form_layout.setHorizontalSpacing(12)
        form_layout.setVerticalSpacing(8)

        self.input_name = QLineEdit()
        self.input_name.setPlaceholderText("Employee Username (unique key)")
        self.input_email = QLineEdit()
        self.input_email.setPlaceholderText("Email")
        self.input_empid = QLineEdit()
        self.input_empid.setPlaceholderText("Employee ID")
        self.input_salary = QLineEdit()
        self.input_salary.setPlaceholderText("Base Salary (Monthly)")
        self.input_days = QLineEdit()
        self.input_days.setPlaceholderText("Attendance (Days Worked)")
        self.input_dept = QLineEdit()
        self.input_dept.setPlaceholderText("Department (optional)")

        form_layout.addWidget(QLabel("Username (key):"), 0, 0)
        form_layout.addWidget(self.input_name, 0, 1)
        form_layout.addWidget(QLabel("Email:"), 1, 0)
        form_layout.addWidget(self.input_email, 1, 1)
        form_layout.addWidget(QLabel("Employee ID:"), 2, 0)
        form_layout.addWidget(self.input_empid, 2, 1)
        form_layout.addWidget(QLabel("Salary (monthly):"), 3, 0)
        form_layout.addWidget(self.input_salary, 3, 1)
        form_layout.addWidget(QLabel("Days worked:"), 4, 0)
        form_layout.addWidget(self.input_days, 4, 1)
        form_layout.addWidget(QLabel("Department:"), 5, 0)
        form_layout.addWidget(self.input_dept, 5, 1)

        form_widget = QWidget()
        form_widget.setLayout(form_layout)
        form_widget.setStyleSheet("background-color: white; padding: 12px; border-radius: 8px;")
        self.content_layout.addWidget(form_widget)

        btn_row = QHBoxLayout()
        save_btn = QPushButton("💾 Save Employee")
        save_btn.setFixedHeight(36)
        save_btn.clicked.connect(self.save_employee_from_manage)
        calc_btn = QPushButton("🧮 Calculate Payroll")
        calc_btn.setFixedHeight(36)
        calc_btn.clicked.connect(self.calculate_payroll_table)
        approve_btn = QPushButton("✅ Approve Payroll")
        approve_btn.setFixedHeight(36)
        approve_btn.clicked.connect(self.approve_payroll)
        btn_row.addWidget(save_btn)
        btn_row.addWidget(calc_btn)
        btn_row.addWidget(approve_btn)
        btn_widget = QWidget()
        btn_widget.setLayout(btn_row)
        self.content_layout.addWidget(btn_widget)

        self.pay_table = QTableWidget()
        self.pay_table.setColumnCount(5)
        self.pay_table.setHorizontalHeaderLabels(["Name", "ID", "Base Salary", "Days Worked", "Calculated Salary"])
        self.pay_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.content_layout.addWidget(self.pay_table)

    def save_employee_from_manage(self):
        key = self.input_name.text().strip()
        if not key:
            QMessageBox.warning(self, "Validation", "Username/key is required.")
            return
        try:
            salary_val = float(self.input_salary.text())
            days_val = int(self.input_days.text())
        except Exception:
            QMessageBox.warning(self, "Validation", "Salary must be a number and Days must be integer.")
            return

        emp = {
            "name": self.input_name.text(),
            "email": self.input_email.text(),
            "id": self.input_empid.text(),
            "salary": salary_val,
            "days": days_val,
            "department": self.input_dept.text() or "Unknown",
            "password": "123",
            "status": "Active"
        }
        self.employees[key] = emp
        save_employees(self.employees)
        QMessageBox.information(self, "Saved", f"Employee '{key}' saved.")
        self.input_name.clear()
        self.input_email.clear()
        self.input_empid.clear()
        self.input_salary.clear()
        self.input_days.clear()
        self.input_dept.clear()

    def calculate_payroll_table(self):
        self.pay_table.setRowCount(0)
        for idx, (key, emp) in enumerate(self.employees.items()):
            salary = (emp.get("salary", 0) / 30) * emp.get("days", 0)
            self.pay_table.insertRow(idx)
            self.pay_table.setItem(idx, 0, QTableWidgetItem(emp.get("name", key)))
            self.pay_table.setItem(idx, 1, QTableWidgetItem(emp.get("id", "")))
            self.pay_table.setItem(idx, 2, QTableWidgetItem(str(emp.get("salary", 0))))
            self.pay_table.setItem(idx, 3, QTableWidgetItem(str(emp.get("days", 0))))
            self.pay_table.setItem(idx, 4, QTableWidgetItem(str(round(salary, 2))))

    def approve_payroll(self):
        QMessageBox.information(self, "Payroll Approved", "Payroll approved and employees notified.")

    # --- Employees list view for admin ---
    def show_employees_view(self):
        self.clear_content()

        header = QHBoxLayout()
        title = QLabel("👥 Employee Data")
        title.setStyleSheet("font-size:18px; font-weight:700;")
        header.addWidget(title)
        header.addStretch()
        logout_btn = QPushButton("Logout")
        logout_btn.setFixedHeight(36)
        logout_btn.clicked.connect(self.logout)
        header.addWidget(logout_btn)
        header_widget = QWidget()
        header_widget.setLayout(header)
        self.content_layout.addWidget(header_widget)

        table = QTableWidget()
        table.setColumnCount(6)
        table.setHorizontalHeaderLabels(["Key", "Name", "ID", "Email", "Department", "Salary"])
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.setRowCount(0)
        for idx, (key, emp) in enumerate(self.employees.items()):
            table.insertRow(idx)
            table.setItem(idx, 0, QTableWidgetItem(key))
            table.setItem(idx, 1, QTableWidgetItem(emp.get("name", "")))
            table.setItem(idx, 2, QTableWidgetItem(emp.get("id", "")))
            table.setItem(idx, 3, QTableWidgetItem(emp.get("email", "")))
            table.setItem(idx, 4, QTableWidgetItem(emp.get("department", "")))
            table.setItem(idx, 5, QTableWidgetItem(str(emp.get("salary", ""))))
        table.setStyleSheet("background-color: white; border-radius: 8px;")
        self.content_layout.addWidget(table)

    def logout(self):
        self.close()
        self.login = AdminLogin()
        self.login.show()


# ------------------ Employee Login ------------------
class EmployeeLogin(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Employee Login")
        self.setGeometry(400, 200, 420, 320)

        layout = QVBoxLayout()
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(12)

        title = QLabel("👤 Employee Login")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 18px; font-weight: 700; color: #0f172a;")
        layout.addWidget(title)

        self.username = QLineEdit()
        self.username.setPlaceholderText("Username (key you used when admin saved you)")
        layout.addWidget(self.username)

        self.password = QLineEdit()
        self.password.setPlaceholderText("Employee Password")
        self.password.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.password)

        self.login_btn = QPushButton("Log In")
        self.login_btn.setObjectName("secondaryBtn")
        self.login_btn.setFixedHeight(44)
        self.login_btn.clicked.connect(self.check_login)
        layout.addWidget(self.login_btn)

        self.back_btn = QPushButton("← Back")
        self.back_btn.setObjectName("primaryBtn")
        self.back_btn.setFixedHeight(36)
        self.back_btn.clicked.connect(self.go_back)
        layout.addWidget(self.back_btn)

        self.setLayout(layout)
        self.setStyleSheet(MainWindow().style())

    def check_login(self):
        employees = load_employees()
        key = self.username.text().strip()
        if key in employees and employees[key].get("password", "") == self.password.text():
            self.emp_view = EmployeeDashboard(key)
            self.emp_view.show()
            self.close()
        else:
            QMessageBox.warning(self, "Error", "Invalid Employee Credentials")

    def go_back(self):
        self.main = MainWindow()
        self.main.show()
        self.close()


# ------------------ Employee Dashboard ------------------
class EmployeeDashboard(QMainWindow):
    def __init__(self, username):
        super().__init__()
        self.username = username
        self.setWindowTitle("Employee Payroll Dashboard")
        self.setGeometry(300, 100, 960, 640)

        self.employees = load_employees()
        if self.username not in self.employees:
            QMessageBox.warning(self, "Error", "Employee data not found.")
            self.close()
            return
        self.emp = self.employees[self.username]

        main_widget = QWidget()
        main_layout = QHBoxLayout()
        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)

        sidebar = self.create_sidebar()
        main_layout.addWidget(sidebar, 0)

        self.content_area = QWidget()
        self.content_layout = QVBoxLayout()
        self.content_layout.setContentsMargins(20, 20, 20, 20)
        self.content_layout.setSpacing(12)
        self.content_area.setLayout(self.content_layout)
        main_layout.addWidget(self.content_area, 1)

        header = QHBoxLayout()
        header.addStretch()
        logout_btn = QPushButton("Logout")
        logout_btn.setFixedHeight(36)
        logout_btn.clicked.connect(self.logout)
        header.addWidget(logout_btn)
        header_widget = QWidget()
        header_widget.setLayout(header)
        self.content_layout.addWidget(header_widget)

        self.show_dashboard_view()

    def create_sidebar(self):
        frame = QFrame()
        frame.setFixedWidth(220)
        frame.setStyleSheet("background-color: white; border-right: 1px solid #e6eef8;")
        layout = QVBoxLayout()
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(10)

        logo = QLabel("💰 SAL SURE")
        logo.setStyleSheet("font-size: 16px; font-weight: 700;")
        layout.addWidget(logo)

        self.btn_dashboard = QPushButton("📊 Dashboard")
        self.btn_dashboard.setFixedHeight(36)
        self.btn_dashboard.clicked.connect(self.show_dashboard_view)
        layout.addWidget(self.btn_dashboard)

        self.btn_payroll = QPushButton("📌 Payroll Status")
        self.btn_payroll.setFixedHeight(36)
        self.btn_payroll.clicked.connect(self.show_payroll_view)
        layout.addWidget(self.btn_payroll)

        layout.addStretch()
        user_label = QLabel(f"👤 {self.username}")
        user_label.setStyleSheet("color: #475569;")
        layout.addWidget(user_label)

        frame.setLayout(layout)
        return frame

    def clear_content(self):
        while self.content_layout.count():
            item = self.content_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

    def show_dashboard_view(self):
        self.clear_content()

        welcome = QLabel(f"Welcome back, {self.emp.get('name', self.username)}! 👋")
        welcome.setStyleSheet("font-size:18px; font-weight:700;")
        self.content_layout.addWidget(welcome)

        # Personal info card
        info_frame = QFrame()
        info_frame.setStyleSheet("background-color: white; border-radius: 8px; padding: 12px;")
        info_layout = QGridLayout()
        info_layout.addWidget(QLabel("Employee ID:"), 0, 0)
        info_layout.addWidget(QLabel(self.emp.get("id", "")), 0, 1)
        info_layout.addWidget(QLabel("Email:"), 1, 0)
        info_layout.addWidget(QLabel(self.emp.get("email", "")), 1, 1)
        info_layout.addWidget(QLabel("Department:"), 2, 0)
        info_layout.addWidget(QLabel(self.emp.get("department", "Unknown")), 2, 1)
        info_layout.addWidget(QLabel("Status:"), 3, 0)
        info_layout.addWidget(QLabel(self.emp.get("status", "Active")), 3, 1)
        info_frame.setLayout(info_layout)
        self.content_layout.addWidget(info_frame)

        # Stats + charts
        stats_row = QHBoxLayout()
        days_worked = self.emp.get("days", 0)
        cpb_attendance = CircularProgressBar(days_worked, 30, "Attendance", "#4f46e5")
        stats_row.addWidget(cpb_attendance)

        base_salary = self.emp.get("salary", 0)
        calculated_salary = (base_salary / 30) * days_worked
        tax = 0.15 * calculated_salary
        net_salary = calculated_salary - tax
        card1 = self.make_stat_card("Base Salary", f"₱{base_salary:.2f}")
        card2 = self.make_stat_card("Net Salary", f"₱{net_salary:.2f}")
        stats_row.addWidget(card1)
        stats_row.addWidget(card2)
        stats_widget = QWidget()
        stats_widget.setLayout(stats_row)
        self.content_layout.addWidget(stats_widget)

        pie = self.create_salary_pie_chart(calculated_salary, tax, net_salary)
        self.content_layout.addWidget(pie)

        cal = QCalendarWidget()
        cal.setFixedHeight(200)
        cal.setStyleSheet("background-color: white; border-radius: 8px;")
        self.content_layout.addWidget(cal)

    def show_payroll_view(self):
        self.clear_content()

        title = QLabel("📌 Payroll Status")
        title.setStyleSheet("font-size:16px; font-weight:700;")
        self.content_layout.addWidget(title)

        table = QTableWidget()
        table.setColumnCount(4)
        table.setHorizontalHeaderLabels(["ID", "Base Salary", "Days Worked", "Net Salary"])
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.setRowCount(1)
        base_salary = self.emp.get("salary", 0)
        days_worked = self.emp.get("days", 0)
        calculated_salary = (base_salary / 30) * days_worked
        tax = 0.15 * calculated_salary
        net_salary = calculated_salary - tax
        table.setItem(0, 0, QTableWidgetItem(self.emp.get("id", "")))
        table.setItem(0, 1, QTableWidgetItem(f"₱{base_salary:.2f}"))
        table.setItem(0, 2, QTableWidgetItem(str(days_worked)))
        table.setItem(0, 3, QTableWidgetItem(f"₱{net_salary:.2f}"))
        table.setStyleSheet("background-color: white; border-radius: 8px;")
        self.content_layout.addWidget(table)

        tax_label = QLabel(f"Tax Deducted: 15% (₱{tax:.2f})")
        tax_label.setStyleSheet("font-size:14px; color: #ef4444;")
        self.content_layout.addWidget(tax_label)

    def make_stat_card(self, title, value):
        w = QFrame()
        w.setFixedSize(220, 100)
        w.setStyleSheet("background-color: white; border-radius: 8px;")
        layout = QVBoxLayout()
        layout.setContentsMargins(12, 12, 12, 12)
        layout.addWidget(QLabel(title))
        val = QLabel(value)
        val.setStyleSheet("font-weight:800; font-size:18px; color: #0f172a;")
        layout.addStretch()
        layout.addWidget(val)
        w.setLayout(layout)
        return w

    def create_salary_pie_chart(self, gross, tax, net):
        series = QPieSeries()
        series.append("Tax", tax if tax > 0 else 1)
        series.append("Net Salary", net if net > 0 else 1)

        colors = ['#ef4444', '#10b981']
        for i, s in enumerate(series.slices()):
            s.setLabelVisible(True)
            s.setColor(QColor(colors[i]))

        chart = QChart()
        chart.addSeries(series)
        chart.setTitle("Salary Breakdown")
        chart.setAnimationOptions(QChart.SeriesAnimations)
        chart.legend().setAlignment(Qt.AlignRight)

        view = QChartView(chart)
        view.setRenderHint(QPainter.Antialiasing)
        view.setMinimumHeight(240)
        view.setStyleSheet("background-color: white; border-radius: 8px;")
        return view

    def logout(self):
        self.close()
        self.login = EmployeeLogin()
        self.login.show()


# ------------------ Run App ------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    # apply an overall app font for nicer appearance
    app.setFont(QFont("Segoe UI", 9))
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())