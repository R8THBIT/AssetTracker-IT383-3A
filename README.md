# Corporate Asset Tracker

A Django-based web application designed to help organizations track, manage, and maintain a history of their corporate assets. It features a responsive user interface with pagination for handling large datasets, a relational database system for logging asset maintenance and repairs, and the ability to export inventory data to CSV files for reporting.

## 🚀 Key Features
* **Data Export (CSV Generation):** Added functionality to export the current asset inventory directly to a spreadsheet. The system generates a downloadable `asset_report.csv` containing the Asset Name, Type, Cost, and Assigned User for seamless integration with Excel.
* **Maintenance Tracking (One-to-Many Relational Database):** Expanded the database architecture with a new `MaintenanceLog` model. Users can log repairs linked directly to specific assets, tracking the service date, repair description, and total cost. If an asset is removed, its maintenance history is safely cascaded and deleted.
* **UI Performance & Pagination:** Upgraded the main Asset List view to handle large-scale enterprise data. The view implements pagination, displaying 5 assets per page with Bootstrap-styled navigation controls (Next, Previous, and page numbers) to optimize browser loading times.
* **Responsive UI Overhaul:** Completely refactored the Authentication and Registration pages using modern Flexbox layouts, dynamic Django form rendering, and custom CSS styling for a highly professional look and feel.

## 📸 Screenshots

### 1. Enterprise Asset Dashboard
Displays the paginated asset list (5 items per page), the "Export to CSV" button, and inline actions for editing, deleting, and maintenance tracking.
![Asset Dashboard](images/AssetList.png)

### 2. Maintenance & History Records
A consolidated view showing the detailed audit trail of an asset alongside its maintenance repair logs and costs.
![History Records](images/MaintenanceLog.png)

### 3. Add Maintenance Record
The specialized form for IT support to log repair descriptions, dates, and costs for specific assets.
![Maintenance Form](images/MaintenanceForm.png)

### 4. Modern Registration UI
Showcasing the custom-styled registration form with a responsive Flexbox layout.
![Registration Page](images/Register.png)

## 🛠️ Tech Stack
* **Backend:** Python, Django
* **Frontend:** HTML5, CSS3, Bootstrap 5
* **Database:** SQLite (Default)
* **Data Handling:** Python `csv` module